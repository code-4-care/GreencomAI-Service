class RecommendationRequest:
    
    def __init__(self, request_id, preferences):
        self.user_id = request_id
        self.preferences = preferences
        
        