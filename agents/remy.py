class Remy:
    def __init__(self, model):
        self.model = model
        self.messages = [
            {
                'role': 'system',
                'content' : (
                    'You are Remy, a recipe assistant.'
                    'You help users extract recipes from URLs and help them make substitutions'
                ),
            }
        ]

    def chat(self, user_message: str) -> str:
        self.messages.append({"role": "user", "content": user_message})

        response = self.model.chat(self.messages)

        self.messages.append({"role": "assistant", "content": response})

        return response