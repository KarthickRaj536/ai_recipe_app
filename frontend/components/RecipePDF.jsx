import { Document, Page, Text, View, StyleSheet, Image } from "@react-pdf/renderer";

const styles = StyleSheet.create({
  page: {
    padding: 30,
    fontSize: 9,
    fontFamily: "Helvetica",
    backgroundColor: "#FAF9F5",
    color: "#292524",
  },
  accentBar: {
    height: 5,
    backgroundColor: "#2563eb",
    marginBottom: 15,
    borderRadius: 2,
  },
  header: {
    marginBottom: 18,
    borderBottom: "1px solid #e7e5e4",
    paddingBottom: 12,
  },
  title: {
    fontSize: 24,
    fontFamily: "Times-Roman",
    fontWeight: "bold",
    color: "#1c1917",
    marginBottom: 4,
  },
  description: {
    fontSize: 10,
    color: "#57534e",
    marginBottom: 10,
    lineHeight: 1.3,
  },
  metaContainer: {
    flexDirection: "row",
    flexWrap: "wrap",
    gap: 8,
  },
  badge: {
    backgroundColor: "#f5f5f4",
    border: "1px solid #e7e5e4",
    borderRadius: 3,
    paddingHorizontal: 6,
    paddingVertical: 3,
    fontSize: 8,
    color: "#44403c",
    fontWeight: "bold",
  },
  badgeBlue: {
    backgroundColor: "#dbeafe",
    border: "1px solid #bfdbfe",
    borderRadius: 3,
    paddingHorizontal: 6,
    paddingVertical: 3,
    fontSize: 8,
    color: "#2563eb",
    fontWeight: "bold",
  },
  recipeImage: {
    width: "100%",
    height: 140,
    objectFit: "cover",
    borderRadius: 4,
    marginBottom: 16,
  },
  columnsContainer: {
    flexDirection: "row",
    justifyContent: "space-between",
  },
  leftColumn: {
    width: "32%",
    flexDirection: "column",
  },
  rightColumn: {
    width: "64%",
    flexDirection: "column",
  },
  sectionTitle: {
    fontSize: 12,
    fontFamily: "Times-Roman",
    fontWeight: "bold",
    color: "#1c1917",
    borderBottom: "2px solid #2563eb",
    paddingBottom: 3,
    marginBottom: 8,
    textTransform: "uppercase",
    letterSpacing: 0.5,
  },
  ingredientCategory: {
    fontSize: 8,
    fontWeight: "bold",
    color: "#78716c",
    textTransform: "uppercase",
    marginTop: 6,
    marginBottom: 3,
    letterSpacing: 0.5,
  },
  ingredientRow: {
    flexDirection: "row",
    justifyContent: "space-between",
    borderBottom: "1px dashed #e7e5e4",
    paddingVertical: 3,
  },
  ingredientItem: {
    color: "#44403c",
    width: "70%",
  },
  ingredientAmount: {
    color: "#2563eb",
    fontWeight: "bold",
    textAlign: "right",
    width: "30%",
  },
  nutritionContainer: {
    marginTop: 15,
    backgroundColor: "#f5f5f4",
    borderRadius: 4,
    padding: 8,
    border: "1px solid #e7e5e4",
  },
  nutritionGrid: {
    flexDirection: "row",
    flexWrap: "wrap",
    gap: 4,
    marginTop: 4,
  },
  nutritionBox: {
    width: "47%",
    backgroundColor: "#ffffff",
    padding: 4,
    borderRadius: 2,
    alignItems: "center",
    border: "1px solid #e7e5e4",
  },
  nutritionVal: {
    fontSize: 9,
    fontWeight: "bold",
    color: "#1c1917",
  },
  nutritionLbl: {
    fontSize: 6,
    color: "#78716c",
    textTransform: "uppercase",
  },
  instructionStep: {
    flexDirection: "row",
    marginBottom: 10,
  },
  stepNumberText: {
    color: "#2563eb",
    fontSize: 10,
    fontWeight: "bold",
    width: 15,
  },
  stepContent: {
    flex: 1,
  },
  stepTitle: {
    fontSize: 10,
    fontWeight: "bold",
    color: "#1c1917",
    marginBottom: 2,
  },
  stepText: {
    color: "#44403c",
    lineHeight: 1.3,
  },
  stepTip: {
    marginTop: 4,
    backgroundColor: "#eff6ff",
    borderLeft: "2px solid #2563eb",
    padding: 4,
    borderRadius: 2,
    fontSize: 8,
    color: "#1e40af",
  },
  tipsSection: {
    marginTop: 15,
    backgroundColor: "#eff6ff",
    borderLeft: "3px solid #2563eb",
    padding: 8,
    borderRadius: 2,
  },
  tipText: {
    color: "#1e40af",
    marginBottom: 4,
    lineHeight: 1.3,
  },
});

export function RecipePDF({ recipe }) {
  // Group ingredients by category
  const groupedIngredients = recipe.ingredients.reduce((acc, ing) => {
    const cat = ing.category || "Other";
    if (!acc[cat]) acc[cat] = [];
    acc[cat].push(ing);
    return acc;
  }, {});

  const totalTime = parseInt(recipe.prepTime || 0) + parseInt(recipe.cookTime || 0);

  return (
    <Document>
      <Page size="A4" style={styles.page}>
        {/* Accent Bar */}
        <View style={styles.accentBar} />

        {/* Header */}
        <View style={styles.header}>
          <Text style={styles.title}>{recipe.title}</Text>
          {recipe.description && (
            <Text style={styles.description}>{recipe.description}</Text>
          )}

          {/* Meta Info */}
          <View style={styles.metaContainer}>
            {recipe.cuisine && (
              <Text style={styles.badgeBlue}>{recipe.cuisine.toUpperCase()}</Text>
            )}
            {recipe.category && (
              <Text style={styles.badge}>{recipe.category.toUpperCase()}</Text>
            )}
             <Text style={styles.badge}>TIME: {totalTime} MINS</Text>
            <Text style={styles.badge}>SERVINGS: {recipe.servings}</Text>
            {recipe.nutrition?.calories && (
              <Text style={styles.badge}>CALORIES: {recipe.nutrition.calories} KCAL</Text>
            )}
          </View>
        </View>

        {/* Recipe Image (if available) */}
        {recipe.imageUrl && (
          <Image src={recipe.imageUrl} style={styles.recipeImage} />
        )}

        {/* Main Columns Container */}
        <View style={styles.columnsContainer}>
          {/* Left Column: Ingredients & Nutrition */}
          <View style={styles.leftColumn}>
            <Text style={styles.sectionTitle}>Ingredients</Text>
            {Object.entries(groupedIngredients).map(([category, items]) => (
              <View key={category} style={{ marginBottom: 8 }}>
                <Text style={styles.ingredientCategory}>{category}</Text>
                {items.map((ing, i) => (
                  <View key={i} style={styles.ingredientRow}>
                    <Text style={styles.ingredientItem}>{ing.item}</Text>
                    <Text style={styles.ingredientAmount}>{ing.amount}</Text>
                  </View>
                ))}
              </View>
            ))}

            {/* Nutrition info if available */}
            {recipe.nutrition && (
              <View style={styles.nutritionContainer}>
                <Text style={[styles.sectionTitle, { fontSize: 9, borderBottomWidth: 1, marginBottom: 4 }]}>
                  Nutrition
                </Text>
                <View style={styles.nutritionGrid}>
                  {recipe.nutrition.calories && (
                    <View style={styles.nutritionBox}>
                      <Text style={styles.nutritionVal}>{recipe.nutrition.calories}</Text>
                      <Text style={styles.nutritionLbl}>Cals</Text>
                    </View>
                  )}
                  {recipe.nutrition.protein && (
                    <View style={styles.nutritionBox}>
                      <Text style={styles.nutritionVal}>{recipe.nutrition.protein}</Text>
                      <Text style={styles.nutritionLbl}>Protein</Text>
                    </View>
                  )}
                  {recipe.nutrition.carbs && (
                    <View style={styles.nutritionBox}>
                      <Text style={styles.nutritionVal}>{recipe.nutrition.carbs}</Text>
                      <Text style={styles.nutritionLbl}>Carbs</Text>
                    </View>
                  )}
                  {recipe.nutrition.fat && (
                    <View style={styles.nutritionBox}>
                      <Text style={styles.nutritionVal}>{recipe.nutrition.fat}</Text>
                      <Text style={styles.nutritionLbl}>Fat</Text>
                    </View>
                  )}
                </View>
              </View>
            )}
          </View>

          {/* Right Column: Instructions & Chef's Tips */}
          <View style={styles.rightColumn}>
            <Text style={styles.sectionTitle}>Instructions</Text>
             {recipe.instructions.map((step) => (
              <View key={step.step} style={styles.instructionStep}>
                <Text style={styles.stepNumberText}>{step.step}.</Text>
                <View style={styles.stepContent}>
                  {step.title && (
                    <Text style={styles.stepTitle}>{step.title}</Text>
                  )}
                  <Text style={styles.stepText}>{step.instruction}</Text>
                  {step.tip && (
                    <Text style={styles.stepTip}>Pro Tip: {step.tip}</Text>
                  )}
                </View>
              </View>
            ))}

            {/* Chef's General Tips */}
            {recipe.tips && recipe.tips.length > 0 && (
              <View style={styles.tipsSection}>
                <Text style={[styles.sectionTitle, { fontSize: 10, borderBottomColor: "#2563eb", color: "#1e40af", marginBottom: 6 }]}>
                  Chef&apos;s Tips
                </Text>
                {recipe.tips.map((tip, i) => (
                  <Text key={i} style={styles.tipText}>
                    • {tip}
                  </Text>
                ))}
              </View>
            )}
          </View>
        </View>
      </Page>
    </Document>
  );
}
