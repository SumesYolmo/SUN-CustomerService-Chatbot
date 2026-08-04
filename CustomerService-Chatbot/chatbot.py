import json
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class CustomerServiceChatbot:

    def __init__(self, knowledge_file="knowledge_base.json"):

        base_dir = os.path.dirname(os.path.abspath(__file__))

        knowledge_path = os.path.join(base_dir, knowledge_file)


        if not os.path.exists(knowledge_path):
            raise FileNotFoundError(
                f"\nknowledge_base.json not found!\n"
                f"Expected location:\n{knowledge_path}"
            )

        with open(knowledge_path, "r", encoding="utf-8") as file:
            self.data = json.load(file)

        self.questions = [item["question"] for item in self.data]
        self.answers = [item["answer"] for item in self.data]

        self.vectorizer = TfidfVectorizer()

        self.question_vectors = self.vectorizer.fit_transform(self.questions)

    def get_response(self, user_input):

        if not user_input.strip():
            return "Please type your question."

        # Convert user input into vector
        user_vector = self.vectorizer.transform([user_input])

        similarity = cosine_similarity(
            user_vector,
            self.question_vectors
        )

        best_match_index = similarity.argmax()

        similarity_score = similarity[0][best_match_index]

        if similarity_score < 0.25:
            return (
                "Sorry, I couldn't understand your question.\n\n"
                "You can ask about:\n"
                "• Order Status\n"
                "• Refund\n"
                "• Shipping\n"
                "• Delivery\n"
                "• Payment\n"
                "• Return Product\n"
                "• Contact Support\n"
                "• Business Hours"
            )

        return self.answers[best_match_index]


if __name__ == "__main__":

    chatbot = CustomerServiceChatbot()

    print("=" * 50)
    print(" CUSTOMER SERVICE CHATBOT ")
    print("=" * 50)
    print("Type 'exit' to quit.\n")

    while True:

        user = input("You : ")

        if user.lower() == "exit":
            print("Bot : Thank you! Have a great day.")
            break

        response = chatbot.get_response(user)

        print("Bot :", response)
        print()