import { auth, currentUser } from "@clerk/nextjs/server";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
const API_TOKEN = process.env.API_TOKEN;

const getAuthHeaders = (includeJson = false) => {
  const headers = {
    Authorization: `Bearer ${API_TOKEN}`,
  };

  if (includeJson) {
    headers["Content-Type"] = "application/json";
  }

  return headers;
};

const normalizeUser = (userData) => {
  if (!userData) return null;

  if (Array.isArray(userData)) {
    return userData[0] || null;
  }

  return userData;
};

export const checkUser = async () => {
  const user = await currentUser();

  if (!user) {
    console.log("No User found");
    return null;
  }

  if (!API_TOKEN) {
    console.error("❌ API_TOKEN is missing in env");
    return null;
  }

  const { has } = await auth();
  const subscriptionTier = has({ plan: "pro" }) ? "pro" : "free";

  try {
    const lookupUrl = `${API_URL}/api/users?clerkId=${encodeURIComponent(user.id)}`;
    const legacyLookupUrl = `${API_URL}/api/users?filters[clerkId][$eq]=${encodeURIComponent(user.id)}`;

    const existingUserResponse = await fetch(lookupUrl, {
      headers: getAuthHeaders(),
      cache: "no-store",
    });

    let existingUserData = null;

    if (existingUserResponse.ok) {
      existingUserData = await existingUserResponse.json();
    } else {
      const legacyResponse = await fetch(legacyLookupUrl, {
        headers: getAuthHeaders(),
        cache: "no-store",
      });

      if (legacyResponse.ok) {
        existingUserData = await legacyResponse.json();
      }
    }

    const existingUser = normalizeUser(existingUserData);
    if (existingUser) {
      const userTier = existingUser.subscriptionTier || existingUser.subscription_tier || "free";

      if (userTier !== subscriptionTier) {
        await fetch(`${API_URL}/api/users/${existingUser.id}`, {
          method: "PUT",
          headers: getAuthHeaders(true),
          body: JSON.stringify({ subscriptionTier }),
        });
      }

      return { ...existingUser, subscriptionTier };
    }

    const rolesResponse = await fetch(`${API_URL}/api/users-permissions/roles`, {
      headers: getAuthHeaders(),
      cache: "no-store",
    });

    if (!rolesResponse.ok) {
      const errorText = await rolesResponse.text();
      console.error("❌ Roles lookup failed:", errorText);
      return null;
    }

    const rolesData = await rolesResponse.json();
    const authenticatedRole = rolesData?.roles?.find?.(
      (role) => role.type === "authenticated"
    );

    const userData = {
      username: user.username || user.emailAddresses?.[0]?.emailAddress?.split("@")[0] || `user_${Date.now()}`,
      email: user.emailAddresses?.[0]?.emailAddress || `${user.id}@clerk.local`,
      password: `clerk_managed_${user.id}_${Date.now()}`,
      confirmed: true,
      blocked: false,
      clerkId: user.id,
      firstName: user.firstName || "",
      lastName: user.lastName || "",
      imageUrl: user.imageUrl || "",
      subscriptionTier,
      ...(authenticatedRole ? { role: authenticatedRole.id } : {}),
    };

    const newUserResponse = await fetch(`${API_URL}/api/users`, {
      method: "POST",
      headers: getAuthHeaders(true),
      body: JSON.stringify(userData),
    });

    if (!newUserResponse.ok) {
      const errorText = await newUserResponse.text();
      console.error("❌ Error creating user:", errorText);
      return null;
    }

    const newUser = await newUserResponse.json();
    return newUser;
  } catch (error) {
    console.error("❌ Error in checkUser:", error.message);
    return null;
  }
};
