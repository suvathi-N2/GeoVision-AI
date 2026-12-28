
class QueryIntent:

    def __init__(self):

        self.intent_keywords = {
            "detection": [
                "find", "identify", "detect",
                "locate", "show"
            ],

            "measurement": [
                "calculate", "measure",
                "percentage", "amount", "area"
            ],

            "description": [
                "describe", "explain",
                "overview", "details"
            ],

            "comparison": [
                "compare", "difference",
                "changes", "change"
            ]
        }

    def identify_intent(self, query):

        if not isinstance(query, str) or not query.strip():
            raise ValueError("Please provide a valid query")

        query = query.lower()

        detected_intents = []

        for intent, keywords in self.intent_keywords.items():

            for keyword in keywords:

                if keyword in query.split():
                    detected_intents.append(intent)
                    break

        if not detected_intents:
            detected_intents.append("general")

        return detected_intents

    def process_intent(self, query):

        intents = self.identify_intent(query)

        return {
            "query": query,
            "identified_intents": intents,
            "intent_count": len(intents)
        }
