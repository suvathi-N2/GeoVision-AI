
from query_processor import QueryProcessor
from query_intent import QueryIntent


class QueryService:

    def __init__(self):

        self.processor = QueryProcessor()
        self.intent_detector = QueryIntent()

    def analyze_query(self, query):

        processed_data = self.processor.process_query(query)

        intent_data = self.intent_detector.process_intent(query)

        result = {
            "original_query": query,
            "processed_query": processed_data["processed_query"],
            "identified_categories": processed_data["identified_categories"],
            "identified_intents": intent_data["identified_intents"],
            "query_status": "processed"
        }

        return result
