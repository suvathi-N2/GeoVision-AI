
import re


class QueryProcessor:

    def __init__(self):
        self.query_categories = {
            "vegetation": [
                "vegetation", "plants", "trees",
                "green areas", "forest"
            ],
            "water": [
                "water", "river", "lake",
                "pond", "water bodies"
            ],
            "buildings": [
                "building", "buildings",
                "houses", "structures",
                "urban areas"
            ],
            "roads": [
                "road", "roads", "highways",
                "streets", "transportation"
            ],
            "general": [
                "analyze", "analyse",
                "describe", "overview",
                "information", "details"
            ]
        }

    def clean_query(self, query):

        if not isinstance(query, str):
            raise ValueError("Query must be a text string")

        query = query.lower().strip()

        query = re.sub(r"[^a-z0-9\s]", " ", query)

        query = re.sub(r"\s+", " ", query)

        if not query:
            raise ValueError("Query cannot be empty")

        return query

    def identify_category(self, query):

        cleaned_query = self.clean_query(query)

        matched_categories = []

        for category, keywords in self.query_categories.items():

            for keyword in keywords:

                if keyword in cleaned_query.split() or keyword in cleaned_query:
                    matched_categories.append(category)
                    break

        if not matched_categories:
            return ["unknown"]

        return matched_categories

    def process_query(self, query):

        cleaned_query = self.clean_query(query)

        categories = self.identify_category(cleaned_query)

        return {
            "original_query": query,
            "processed_query": cleaned_query,
            "identified_categories": categories,
            "category_count": len(categories)
        }
