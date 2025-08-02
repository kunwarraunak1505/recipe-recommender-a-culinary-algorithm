import networkx as nx

# Sample recipe data (replace with your actual data)
recipes = {
    "Recipe A": {"ingredients": ["tomato", "onion", "garlic"], "dietary": ["vegetarian"]},
    "Recipe B": {"ingredients": ["chicken", "onion", "potato"], "dietary": ["non-vegetarian"]},
    "Recipe C": {"ingredients": ["tomato", "basil", "mozzarella"], "dietary": ["vegetarian", "dairy"]},
    "Recipe D": {"ingredients": ["beef", "carrot", "potato"], "dietary": ["non-vegetarian"]},
    "Recipe E": {"ingredients": ["spinach", "feta", "onion"], "dietary": ["vegetarian", "dairy"]}
}

# Create a graph
graph = nx.Graph()

# Add nodes for recipes
for recipe, data in recipes.items():
    graph.add_node(recipe, ingredients=data["ingredients"], dietary=data["dietary"])

# Add edges based on shared ingredients (customize edge weight as needed)
for recipe1, data1 in recipes.items():
    for recipe2, data2 in recipes.items():
        if recipe1 != recipe2:
            common_ingredients = set(data1["ingredients"]) & set(data2["ingredients"])
            if common_ingredients:
                graph.add_edge(recipe1, recipe2, weight=len(common_ingredients))


# User preferences (replace with your actual user preferences)
user_preferences = {
    "ingredients": ["tomato", "onion"],
    "dietary": ["vegetarian"]
}

# Find recommended recipes
def recommend_recipes(graph, user_preferences):
    recommendations = []
    for recipe in graph.nodes:
        recipe_data = graph.nodes[recipe]
        ingredient_match = len(set(user_preferences["ingredients"]) & set(recipe_data["ingredients"]))
        dietary_match = all(diet in recipe_data["dietary"] for diet in user_preferences["dietary"])
        if ingredient_match > 0 and dietary_match:
            recommendations.append((recipe, ingredient_match))
    recommendations.sort(key=lambda x: x[1], reverse=True)
    return recommendations

recommended_recipes = recommend_recipes(graph, user_preferences)

# Print recommendations
print("Recommended Recipes:")
for recipe, score in recommended_recipes:
    print(f"- {recipe} (Score: {score})")

#Error Handling for empty user preferences
if not user_preferences["ingredients"] and not user_preferences["dietary"]:
    print("Please provide some user preferences.")

#Error Handling for no matching recipes
if not recommended_recipes:
    print("No recipes match your preferences.")