import nltk 
import string #to remove ""
from nltk.tokenize import word_tokenize # to split words
from sklearn.feature_extraction.text import TfidfVectorizer #weight calculation of words
from sklearn.metrics.pairwise import cosine_similarity #to check the relation
import nltk
nltk.download('punkt_tab')
nltk.download('punkt')
data={"What is your name" :" Srija ",
           "Where are you from" : "Chennai,Tamilnadu",
            "How are you":"Fine",
            "What is your mothers name":"Shobana",
            "What is your fathers name":"Sugumar",
            "What is my brothers name":"Sriharri",
            "What mark did sriharri get in 10th":"415",
            "Whats your bestfriend name":"Swathi",
            "What colour do you like":"Black",
            "Whats your 12th mark":"549",
            "Whats your 10th mark":"472",
            "What is your hobby":"Sleeping",
            "What salary do you expect":"20lpa",
            "What is your goal":"AI Engineer",
            "Where did you complete your B.Tech":"VEC,Chennai",
           "What is your highest education":"B.tech",
           "Where did you complete your schooling":"Everwin",
           "Currently what are you doing":"B.tech",
           "What are your strengths" : "Leadership,Communication",
           "What are your weakness":"Taking a lot of responsibilities at the same time",
           "What is your favourite food":"Biryani",
           "What is your age":"18",
           "Date of birth":"26-06-2008"}
def preprocess(text):
 text=text.lower()
 text=text.translate(
    str.maketrans('','',
                  string.punctuation)
    )
 token=word_tokenize(text)
 return " ".join(token)
question=list(data.keys())
processed_questions=[preprocess(q)
                     for q in question
                     ]
vector=TfidfVectorizer()
q_vector=vector.fit_transform(processed_questions)
def chatbot(user_query):
  processed_query=preprocess(user_query)
  user_vector=vector.transform([processed_query])
  similar_scores=cosine_similarity(user_vector,q_vector)
  best_match=similar_scores.argmax()
  best_score=similar_scores[0][best_match]
  if best_score > 0.9:
   return data[question[best_match]]
  return "Sorry,We couldn't find relevant answer"
print("##"*20)
print("            CHATBOT        ")
print("##"*20)
while True:
    inputs=input("")
    if inputs.lower()=="exit":
        print("Bot:Goodbye Human")
        break
    response = chatbot(inputs)
    print("Bot:",response)












