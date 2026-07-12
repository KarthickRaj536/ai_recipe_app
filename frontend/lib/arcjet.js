import arcjet, { shield, tokenBucket, detectBot } from "@arcjet/next";

const isArcjetConfigured = !!process.env.ARCJET_KEY;

// Mock decision helper that always allows the request
const createMockDecision = () => ({
  isDenied: () => false,
  reason: {
    isRateLimit: () => false,
    isBot: () => false,
    isShield: () => false,
  },
});

// Base Arcjet instance with global protections
export const aj = isArcjetConfigured
  ? arcjet({
      key: process.env.ARCJET_KEY,
      rules: [
        // Shield WAF - protect against common attacks
        shield({
          mode: "LIVE", // Use "DRY_RUN" during development to test
        }),

        // Bot protection - allow search engines only
        detectBot({
          mode: "LIVE",
          allow: ["CATEGORY:SEARCH_ENGINE"],
        }),
      ],
    })
  : { protect: async () => createMockDecision() };

// Free tier pantry scan limits (10 scans per month)
export const freePantryScans = isArcjetConfigured
  ? aj.withRule(
      tokenBucket({
        mode: "LIVE",
        characteristics: ["userId"], // Track by Clerk user ID
        refillRate: 10, // 10 tokens
        interval: "30d", // per month (30 days)
        capacity: 10, // max 10 tokens
      })
    )
  : { protect: async () => createMockDecision() };

// Free tier meal recommendations (5 per month)
export const freeMealRecommendations = isArcjetConfigured
  ? aj.withRule(
      tokenBucket({
        mode: "LIVE",
        characteristics: ["userId"],
        refillRate: 5,
        interval: "30d",
        capacity: 5,
      })
    )
  : { protect: async () => createMockDecision() };

// Pro tier - effectively unlimited (very high limits)
// 1000 requests per day should be more than enough for any user
export const proTierLimit = isArcjetConfigured
  ? aj.withRule(
      tokenBucket({
        mode: "LIVE",
        characteristics: ["userId"],
        refillRate: 1000,
        interval: "1d",
        capacity: 1000,
      })
    )
  : { protect: async () => createMockDecision() };
