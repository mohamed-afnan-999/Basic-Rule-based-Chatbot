import random, time

# --- KNOWLEDGE REPRESENTATION --- (Structure - Topic (key) -> {User_type -> Response} (value))
knowledge_base = {
    'ai' : {
        'beginner' : "AI is a computer system that can learn and solve problems, kind of like a human brain.",
        'intermediate': "AI is a dedicated field in computer science that deals with developing of models with human-like intelligence - not only scientific or academic but emotional too.",
        'expert' : "AI involves creating algorithms that allow computers to perform tasks requiring human intelligence, such as visual perception and decision-making. Such algorithms are capable of evolving over-time through self-learning without any pre-programming."
    },
    'what is ai': {
        'beginner' : "AI is a computer system that can learn and solve problems, kind of like a human brain.",
        'intermediate': "AI is a dedicated field in computer science that deals with developing of models with human-like intelligence - not only scientific or academic but emotional too.",
        'expert' : "AI involves creating algorithms that allow computers to perform tasks requiring human intelligence, such as visual perception and decision-making. Such algorithms are capable of evolving over-time through self-learning without any pre-programming."
    },
    'will ai take my job' : {
        'beginner' : "Don't panic! AI will will help you do your job faster and better.",
        'intermediate': "AI will likely automate repetitive tasks and enhance speed but it will not put people out of jobs, but create more jobs.",
        'expert' : "AI will take over the repetitive tasks through automation, but critical thinking and creativity is something that AI can never achieve. Humans need to focus on upskilling and keeping in current with the newer technologies."
    },
    'intelligent agents and how are they used' : {
        'beginner' : "An intelligent agent is a program that can observe its surrounding 👀 and perform actions accordingly to achieve a set goal 🎯, all while being able to learn and adapt through experience",
        'intermediate': "An intelligent agent is a system that perceives its environment and takes actions to maximize its chances of success.",
        'expert' : "In control theory, an intelligent agent is a system that uses sensors to observe its surroundings and map its perceptions to actions on the environment to optimize a performance measure."
    },
    'take over the world': {
        'beginner' : "That is just in movies like Terminator where Skynet sends killing-machines like the 🤖 T-1000 to ELIMINATE ☠️ THE RESISTAAAANCEEEEE!! However, that's not going to happen ever!! 😉",
        'intermediate': "Most experts agree that it is highly unlikey that AI will take over the world.",
        'expert' : "The possibility of a \'Machine Singularity\' is only theoretical right now and highly improbable with current AI capabilities. "
    },
    'ai improve jobs':{
        'beginner' : "AI can automate repetitive tasks, can enable us to do rest of our work faster.",
        'intermediate' : "AI will lead to upskilling of working individuals and set higher standards for hiring, demanding skill, talent and specialisation.",
        'expert' : "AI will certainly replace the tedious repetitive work with demanding specialised skills and domain specific knowledge for hiring."
    },
    'turing test': {
        'beginner': "It is a test to see if a machine can prove to a human that is also human.",
        "intermediate": "It is a test proposed by Alan Turing, that tests if a machine is indistinguishable from a human in text-based conversations",
        "expert": "The Turing Test, originally called the 'Imitation Game', evaluates a machine's ability to exhibit intelligent behavior equivalent to, or indistinguishable from, that of a human."
    },
    'neural networks': {
        'beginner': "A neural network is a artifical brain that can learn stuff like a human.",
        'intermediate': "A series of algorithms that try to recognize underlying relationships in a set of data through a process that mimics the way the human brain operates.",
        'expert': "Artificial Neural Networks structurally consist of input, hidden, and output layers. They rely on weights and biases adjusted during training (backpropagation) to minimize error and enable learning."
    },
    'ai in education': {
        'beginner' : "AI can help students learn faster by building personalised study plans and guiding them in homeworks.",
        'intermediate' : "AI systems are primarily used for adaptive learning, where the curriculum adjusts dynamically based on the student's performance and knowledge gaps, and for automated administrative tasks.",
        'expert' : "AI applications in education include Intelligent Tutoring Systems, learning analytics for identifying 'at-risk' students through predictive modeling, and using NLP for automated essay scoring."
    },
    'machine learning': {
        'beginner': "Machine Learning deals with statistical algorithms and models that enable computer & machines to learn from examples without being explicitly programmed to do so.",
        'intermediate': "ML is a subset of AI where algorithms improve their performance on a specific task through experience and data.",
        'expert': "Machine Learning involves algorithms (like regression, K-means clustering & Self-organising maps) that can learn from data, and make predictions or decisions without being explicitly programmed."
    }
}

# Emotions categorised by keywords
emotions = {
    'happy' : ['happy', 'great', 'good mood', 'excited', 'excellent'], 
    'sad' : ['moody', 'depressed', 'sad', 'little down', 'down', 'bad'],
    'angry' : ['enraged', 'angry', 'anger', 'mad', 'hate'],
    'anxious' : ['scared', 'worry', 'afraid', 'anxious', 'worried'],
}

# Quiz Data - GAME MODE
trivia_game = {
    "Who is the father of computing?" : "Alan Turing",
    "Can AI read your mind?" : "No",
    "Who is considered the first computer programmer?": "Ada Lovelace",
    "What computer was the first to have a graphical user interface (GUI) and a mouse?": "Apple Lisa",
    "What does the 'F' in the F1 to F12 keys on a computer keyboard stand for?": "Function",
    "What kind of fruit was used to name a computer in 1984?" : "Apple",
    "Pixar created a 1995 blockbuster hit move using computer animation What was the title of the movie?": "Toy Story",
    "Red Hat and Yellow Dog are computer outfits that distributed an alternative computer operating system What was the name of the system?": "Linux",
    "The Dancing Baby computer generated 3D image danced it's way onto what TV show in 1998?": "Ally McBeal"
}         

class Chatbot:
    def __init__(self, bot_name):
        self.bot_name = bot_name
        self.knowledge_base = knowledge_base
        self.emotions_knowledge = emotions 
        self.trivia_data = trivia_game

        # --- MEMORY ---
        self.username = ''
        self.user_level = 'beginner'
        self.last_topic = None              # the last discussed topic

        self.greetings = ['Hi there.', 'Hello!', 'Great to see you!', 'Nice to meet you!', 'Hi', 'Hello', 'Good to meet you']
        self.responses_to_unknown = ['I\'m afraid I don\'t understand', 'I\'m sorry. I do not know the answer to that.']
        self.exit_keywords = ['exit', 'bye', 'see you', 'stop', 'goodbye', 'quit']
        self.noise_words = ['i', 'am', 'this', 'a', 'an', 'in', 'at', 'on', 'about', 'tell', 'me'] + self.exit_keywords
        self.game_cheers = ['Amazing', 'You are a pro at this!', 'Noo wayy!!! Awesome!']

    def calc_levenshtein_dist(self, word1, word2):
        '''Measures similarity of 2 strings'''
        distance_matrix = [[0 for _ in range(len(word2)+1)] for _ in range(len(word1)+1)]

        # initialising first row and first column with values from [0 to (length(word2)-1)] and [0 to (length(word1)-1)] repectively
        for i in range(len(word2)+1):   
            distance_matrix[0][i] = i
        for j in range(len(word1)+1):
            distance_matrix[j][0] = j

        for i in range(1, len(word1)+1):
            for j in range(1, len(word2)+1):
                if word1[i-1] == word2[j-1]:
                    cost = 0
                else:
                    cost = 1
                deletion = distance_matrix[i - 1][j] + 1
                insertion = distance_matrix[i][j - 1] + 1
                substitution = distance_matrix[i - 1][j - 1] + cost
                distance_matrix[i][j] = min(deletion, insertion, substitution)  # current cell value is set to minimum of the 3 operations
        
        levenshtein_distance = distance_matrix[len(word1)][len(word2)]          # the final distance is at the bottom-right of the distance matrix
        return levenshtein_distance

    def get_user_details(self):
        '''Gets some user details to remember in future conversations'''

        print(f"{self.bot_name}: {random.choice(self.greetings)} What is your name? ")
        self.username = input("User: ")

        # Mapping crisp input to a fuzzy set
        print(f"{self.bot_name}: Hi {self.username}! I am {self.bot_name}, your personal chat-based assistant on the topic of AI.\nOn a scale of 1 to 10, rate your current knowldge on AI.")
        try:
            knowledge_rating = int(input(f"{self.username}: "))
        except ValueError:
            print(f"{self.bot_name}: Invalid input. Assuming beginner.")
            knowledge_rating = 3

        # -- FUZZY INFERENCING --
        if knowledge_rating >= 7:
            self.user_level = 'expert'
            print(f"{self.bot_name}: Understood. I will provide expert-level, technical answers.\n")
        elif 4 <= knowledge_rating <= 6:
            self.user_level = 'intermediate'
            print(f"{self.bot_name}: Awesome, I will provide balanced answers.")
        else:
            self.user_level = 'beginner'
            print(f"{self.bot_name}: No problem! I will keep it as simple as possible.\n")

    def preprocess_input(self, user_input):
        ''' Handles noise words and punctuations from the user input and returns cleaned input '''

        punctuations = [',', '?', '!', '.', '\'', '\"', ';'] 
        for p in punctuations:
            user_input = user_input.replace(p, '')

        words = user_input.lower().split()
        true_words = [w for w in words if w not in self.noise_words]

        cleaned_input = ' '.join(true_words)
        return cleaned_input

    def search_engine(self, user_input):
        ''' Searches through knowledge base for the best matching topic relevant to user input '''
        cleaned_input = self.preprocess_input(user_input)
        best_topic = None
        score = 999

        for topic in self.knowledge_base.keys():
            if topic in cleaned_input:
                return topic
            
            # check for similarity
            edit_distance = self.calc_levenshtein_dist(cleaned_input, topic)
            # Normalised score with respect to length of input - score of 0.0 is perfect, 1.0 is really bad
            normalised_score = edit_distance / max(len(topic), 1)

            if normalised_score < score:
                score = normalised_score
                best_topic = topic
        if score < 0.55:        # Threshold check
            return best_topic
        return None

    def detect_emotion(self, user_input):
        ''' Detects user's emotions and curates a specific pre-response '''

        detected_emotion = 'neutral'
        for emotion, expressions in self.emotions_knowledge.items():
            for word in expressions:
                if word in user_input.lower():
                    detected_emotion = emotion 
                    break
        
        if detected_emotion == 'sad':
            pre_response = "You seem a little down today, would you like to share it with me?"
        elif detected_emotion == 'happy':
            pre_response = "You seem really cheerful today. Always stay this way!"
        elif detected_emotion == 'angry':
            pre_response = "Whoa! You are not in a good mood today. I would be glad to help out."
        elif detected_emotion == 'anxious':
            pre_response = "You seem concerned. Don't worry."
        else:
            pre_response = ''

        return detected_emotion, pre_response

    def typing_delay(self, input_size):
        ''' Simulates Human Factors - Thinking & Processing Time - Introduces reasonable delay in responses proportional to query length '''

        delay = min(1.8, input_size * 0.05)
        print(f"{self.bot_name}: Thinking.....", end = '\r')    # status bar
        time.sleep(delay)
        print(" " * 20, end='\r')   # Clear status bar
    
    def trivia(self):
        ''' Asks 8 Trivia questions to user '''

        print(f"\n{self.bot_name} ALRIIIGHHHHT!!!")
        print(f"{self.bot_name} Let's see how much you truuuulyy know about Tech industry and Computer Science!!!\n")
        q_no = 1
        score = 0

        for question, answer in self.trivia_data.items():
            if q_no > 5:                # limit trivia to 8 questions
                print(f"Game Over")
                if score >= 5:
                    print(f"{self.bot_name}: Congratulations! You scored {score}/5! You win!")
                else:
                    print(f"{self.bot_name}: Oh no! You lose! You scored {score}/5")
                break 

            print(f"{self.bot_name}: Q{q_no} : {question}")
            ans = input(f"{self.username}: ").lower()
            ans = self.preprocess_input(ans)
            q_no += 1

            disimilarity = self.calc_levenshtein_dist(ans, answer.lower())
            if disimilarity <= 2.2:
                score += 1
                print(f"{self.bot_name}: {random.choice(self.game_cheers)} You are right!")
            else:
                print(f"{self.bot_name}: Good try! But the right answer is: {answer}")

    def negotiate(self):
        '''Negotiate with user if chatbot does not know answer'''

        topics = list(self.knowledge_base.keys())
        suggested_topic = random.choice(topics)
        print(f"{self.bot_name}: I'm not sure about that but I can tell you about {suggested_topic} if you're interested? (Yes/No)")
        reply = input(f"{self.username}: ")
        if reply.lower() in ['y', 'yes', 'sure']:
            return suggested_topic
        else: 
            return None

    def chat(self):
        '''Interacting with chatbot'''
        self.get_user_details()
        print(f"{self.bot_name}: Ask me about AI in Jobs, Education, and specialisations like neural networks and machine learning! Or just play a fun trivia!\n")

        while True:
            user_query = input(f"{self.username}: ").lower()
            input_size = sum(len(w) for w in user_query.split())

            # --- if query empty, ask again ---
            if not user_query.strip():
                continue

            # --- if user wants to end session ---
            if user_query in self.exit_keywords: 
                print(f"{self.bot_name}: Goodbye, {self.username}")
                break

            # --- if user is greeting again ---
            greeted = False
            for greet in self.greetings:
                if greet.lower() == user_query:
                    print(f"{self.bot_name}: {random.choice(self.greetings)}")
                    greeted = True
                    break
            if greeted:
                continue

            # --- if user is asking about 'previous' topic ---
            if "more" in user_query and self.last_topic is not None:
                response = self.knowledge_base[self.last_topic]['expert']
                self.typing_delay(input_size)
                print(f"{self.bot_name}: Here's a more detailed explanation - {response}")
                continue

            # --- if user want to play a game ---
            if "quiz" in user_query or "game" in user_query or "trivia" in user_query:
                self.trivia()
                continue

            # --- Emotion Detection & Processing ---
            _, pre_response = self.detect_emotion(user_query)
            topic = self.search_engine(user_query)

            # Give apropriate, truthful responses based on topic's availability in database
            if topic:
                self.last_topic = topic
                answer = self.knowledge_base[topic][self.user_level]
                response = answer if pre_response in ['', None] else (pre_response + '\n' + answer)
                self.typing_delay(input_size)
                print(f"{self.bot_name}: {response}")
            else:
                # Negotiate a topic
                negotiated_topic = self.negotiate()
                if negotiated_topic:
                    self.last_topic = negotiated_topic
                    response = self.knowledge_base[negotiated_topic][self.user_level]
                    print(f"{self.bot_name}: {response}")
                else:
                    print(f"{self.bot_name}: Ask me something else!")
        print(f"{self.bot_name}: Human-Chatbot Conversation completed. \nThank you for using Afnan's first Chatbot!")

# running the chatbot script
if __name__ == '__main__':
    bot = input("Enter a name for the chatbot: ")
    if bot in [None, '']:
        bot = 'ChatBot'
    chatbot = Chatbot(bot)
    chatbot.chat()