from flask import Flask, render_template, request, jsonify
from gemini import geminianswer
import webbrowser

# Information 

college_info={
    "introduction": '''Green Valley College is an educational institution in Putalisadak, Kathmandu, Nepal. It aims to provide quality education and support learners' academic and personal development. The college offers experienced faculty, well-equipped classrooms, and extracurricular activities. Its focus includes practical learning, discipline, and preparing learners to contribute positively to society.''',
    
    "location":{
        "address":"Green Valley College is located at Putalisadak, Kathmandu, Nepal",
        "direction":"It is located near Putalisadak Chowk, making it convenient for visitors to find"
        },
    
    "contact":{
        "phone_no":"+977-01-5550123",
        "gmail":"info@greenvalleycollege.edu.np",
    },
    
    "established":'''Green Valley College was established on 15 June 2005. Its vision is to provide quality education and opportunities for students to achieve professional excellence.''',
    
    "principal":'''The principal is listed as Mr. Demo. The college describes its goals as maintaining academic excellence, supporting a positive learning environment, and helping students achieve their personal goals.''',
    
    "facilities": {
    
    "physics_lab": '''The Physics Laboratory is on the second floor beside the staircase. It provides space for practical physics learning and experiments.''',

    "chemistry_lab": '''The Chemistry Laboratory is on the first floor and supports practical chemistry learning and demonstrations.''',

    "botany_lab": '''The Botany Laboratory is on the first floor, across the connecting bridge. It is used to study plants, their structures, and life processes.''',

    "zoology_lab": '''The Zoology Laboratory is on the first floor, across the connecting bridge. It is used to study animals, their structures, and life processes.''',

    "computer_lab": '''The Computer Laboratory is on the top floor, at the far end before the balcony. It provides computers and software for practical learning.''',

    "cafeteria": '''The cafeteria is on the left side near the entrance. It occupies two floors and provides refreshments for staff.''',

    "library": {
        "introduction": """The Green Valley College Library provides students with a quiet and supportive environment for reading, studying, and academic research. It offers a collection of books and learning resources to support students in their studies and expand their knowledge. Students can use the library for individual study, reference, and academic preparation.""",
        "location": "Located inside the college building, 2nd floor.",
        "opening_hours": "Sunday to Friday, 10:00 AM to 4:00 PM. Closed on public holidays.",
        "rules": "Students must remain quiet, avoid eating in the library, and avoid disturbing others. Students must present their college ID and handle books carefully.",
        "borrowing_policy": "Each student can borrow a maximum of 3 books at a time for 3 days. Books must be returned in good condition. Late returns may result in fines or borrowing restrictions."}
    },
    
    "teachers": {
    "ram": {
        "name": "His name is Ram Sharma.",
        "subject": "He teaches Python.",
        "qualification": "He holds an MSc in Computer Science.",
        "department": "He belongs to the Computer Science department.",
        "introduction": "He teaches Python and focuses on programming fundamentals and practical coding skills. He encourages students to develop logical thinking and build real-world programming projects."
    },

    "hari": {
        "name": "His name is Hari Pokhrel.",
        "subject": "He teaches Mathematics.",
        "qualification": "He holds an MSc in Mathematics.",
        "department": "He belongs to the Mathematics department.",
        "introduction": "He specializes in algebra and mathematical problem-solving. He explains concepts through practical examples and encourages students to develop strong analytical skills."
    },

    "sita": {
        "name": "Her name is Sita Karki.",
        "subject": "She teaches Physics.",
        "qualification": "She holds an MSc in Physics.",
        "department": "She belongs to the Science department.",
        "introduction": "She helps students understand physics principles through practical learning and examples from everyday life."
    },

    "gita": {
        "name": "Her name is Gita Rajput.",
        "subject": "She teaches Chemistry.",
        "qualification": "She holds an MSc in Chemistry.",
        "department": "She belongs to the Science department.",
        "introduction": "She specializes in chemical reactions, organic chemistry, and laboratory practice. She encourages students to learn chemistry through practical demonstrations."}
    },
    
    "streams": {
    "introduction": """The chatbot has information about Computer Science, Biology, Commerce, and Hotel Management. Each offers a different area of study. Which would you like to know more about?""",

    "computer_science": """Computer Science covers computers, programming, software development, information technology, and problem-solving. Students learn how technology can be used to address real-world problems.""",

    "biology": {
        "introduction": """Biology covers living organisms, human biology, plants, and life processes. The listed options are Biology with Mathematics and Biology with Social Studies.""",

        "biology_with_math": """This option combines Biology with
        Mathematics. It is suitable for students interested in
        biological sciences as well as mathematical subjects.""",

        "biology_with_social": """This option combines Biology with
        Social Studies. It allows students to study biological
        sciences alongside social science subjects."""
    },

    "commerce": """Commerce covers business, accounting, and economics. Students learn about financial management and how businesses operate.""",

    "hotel_management": """Hotel Management covers hospitality, hotel operations, beverage services, tourism, customer service, and event management. Students develop practical skills for the hospitality industry."""
    }, 
    
    "sections":{
    "11": {
        "morning_computer_science": {
            "babbage": "This is a Computer Science section. Its room number is 37.",
            "curie": "This is a Computer Science section. Its room number is 28.",
            "newton": "This is a Computer Science section. Its room number is 38.",
            "pascal": "This is a Computer Science section. Its room number is 29."
        },

        "day_computer_science": {
            "neumann": "This is a Computer Science section. Its room number is 25.",
            "planck": "This is a Computer Science section. Its room number is Hall-A/26."
        },

        "morning_biology": {
            "franklin": "This is a Biology section. Its room number is 33.",
            "darwin": "This is a Biology section. Its room number is 34.",
            "higgs": "This is a Biology section. Its room number is 36.",
            "ostwald": "This is a Biology section. Its room number is 35.",
            "arrhenius": "This is a Biology section. Its room number is 30.",
            "henderson": "This is a Biology section. Its room number is 31.",
            "morgan": "This is a Biology section. Its room number is 32."
        },

        "day_biology": {
            "kelvin": "This is a Biology section. Its room number is 27.",
            "rutherford": "This is a Biology section. Its room number is 18.",
            "stephen": "This is a Biology section. Its room number is 21.",
            "mendel": "This is a Biology section. Its room number is 17."
        }
    },

    "12": {
        "morning_computer_science": {
            "tesla": "This is a Computer Science section. Its room number is 27.",
            "einstein": "This is a Computer Science section. Its room number is 17.",
            "thomson": "This is a Computer Science section. Its room number is 21.",
            "millikan": "This is a Computer Science section. Its room number is 16.",
            "maxwell": "This is a Computer Science section. Its room number is 18."
        },

        "day_computer_science": {
            "faraday": "This is a Computer Science section. Its room number is 37/23."
        },

        "morning_biology": {
            "richet": "This is a Biology section. Its room number is 25.",
            "wallace": "This is a Biology section. Its room number is 22.",
            "ivan": "This is a Biology section. Its room number is 23.",
            "linnaeus": "This is a Biology section. Its room number is 26.",
            "jacobus": "This is a Biology section. Its room number is 24.",
            "dalton": "This is a Biology section. Its room number is 20."
        },

        "day_biology": {
            "lamarck": "This is a Biology section. Its room number is 30/16.",
            "lenz": "This is a Biology section. Its room number is 31/20.",
            "pasteur": "This is a Biology section. Its room number is 28/22.",
            "galileo": "This is a Biology section. Its room number is 38/24."
            }
        }
    },
    
    "rules": {
    "all_rules": """All students must follow college rules and maintain discipline. They must respect teachers and fellow students, attend classes regularly, wear the prescribed uniform, keep the campus clean, and follow examination guidelines.""",

    "attendance_rules": """Students must maintain at least 75% attendance
    in each subject to be eligible for final examinations.
    Attendance is recorded daily. Students arriving more than
    15 minutes late may be marked absent.""",

    "clothing_rules": """Students must wear the prescribed college uniform.
    Uniforms must be kept clean and in good condition.
    Students must carry their college ID cards.""",

    "discipline_rules": """Students must respect classmates.
    Bullying, fighting, and disruptive behavior are prohibited.""",

    "mobile_phone_rules": """Mobile phones must remain on silent mode
    during classes. Students cannot use phones during examinations."""
    },
}


h=["he","his","him"]
s=["she","her"]
sections=[
    "class", "room","section",
    "babbage", "curie", "newton", "pascal",
    "neumann", "planck", "franklin", "darwin",
    "higgs", "ostwald", "arrhenius", "henderson",
    "morgan", "kelvin", "rutherford", "stephen",
    "mendel", "tesla", "einstein", "thomson",
    "millikan", "maxwell", "faraday", "richet",
    "wallace", "ivan", "linnaeus", "jacobus",
    "dalton", "lamarck", "lenz", "pasteur",
    "galileo"
]
male_teacher=["he","him","his"]
female_teacher=["she","her"]



class collegebot():
    def __init__(self):
        self.info=college_info
        self.teacher_name=None
        self.information=None
        
    def teacher(self,user,info):
        if user not in self.info["teachers"]:
            return "please add correct name"
        if info not in self.info["teachers"][user]:
            return "we dont have this info"
        return f"BOT:{self.info["teachers"][user][info]}"
        
    def answer(self,user):
        user=user.strip().lower() 

        
        # greet,bye,thanks
        if user in ["hi","hello","hey"]:
            return "BOT:Hey! How can I help you today?"
        if user in ["thanks","thankyou","thank you"]:
            return "BOT:Anytime! Let me know if you need anything else"
        if user in ["bye","byeee","seeyou","see you"]:
            return "BOT:Bye! Feel free to come back anytime."
        
        
        if user in ["help", "what can you answer", "what can i ask"]:
            return (
        "BOT: I can answer questions about the college, location and contact details, "
        "facilities, teachers, courses, college rules, and sections or room numbers. "
        "Try asking, 'Where is the library?' or 'What subject does Ram teach?'")
    
        
        # info
        if "general information" in user or "college" in user  or "about college" in user or "info" in user.split() or "about the college" in user:
            return f"BOT:{self.info.get("introduction")}"
        # for address
        elif ("location") in user or "how to reach" in user or "reach" in user or "direction" in user or "locatedcollege" in user :
            if "direction" in user or "how to reach" in user or "reach" in user:
                return f"BOT:{self.info["location"].get("direction")}"
            else:
                return f"BOT:{self.info["location"].get("address")}"
        # for contact
        elif "contact" in user or "phone no" in user or "gmail" in user:
            if "gmail" in user :
                return f"BOT:{self.info["contact"].get("gmail")}"
            else:
                return f"BOT:{self.info["contact"].get("phone_no")}"
        # established
        elif "establish" in user or "made" in user :
            return f"BOT:{self.info.get("established")}"
        # for principal
        elif "principal" in user :
            return f"BOT:{self.info.get("principal")}"
        # for facilities
        elif "physics lab" in user or "chemistry lab" in user or "botany lab" in user or "zoology lab" in user or "cafeteria" in user or "lab" in user or "computer lab" in user or "library" in user or "cafe" in user :
            if "physics lab" in user :
                return f"BOT:{self.info["facilities"].get("physics_lab")}"
            
            elif "chemistry lab" in user:
                return f"BOT:{self.info['facilities'].get('chemistry_lab')}"
            
            elif "botany lab" in user :
                return f"BOT:{self.info["facilities"].get("botany_lab")}"
            
            elif "zoology lab" in user :
                return f"BOT:{self.info["facilities"].get("zoology_lab")}"
            
            elif "computer lab" in user :
                return f"BOT:{self.info["facilities"].get("computer_lab")}"
            
            elif "cafeteria" in user or "cafe" in user :
                return f"BOT:{self.info["facilities"].get("cafeteria")}"
            elif "library" in user :
                if "location" in user  or "where" in user :
                    return f"BOT:{self.info["facilities"]["library"].get("location")}"
                elif "opening time" in user or "time " in user or "when" in user:
                    return f"BOT:{self.info["facilities"]["library"].get("opening_hours")}"
                elif "rules" in user:
                    return f"BOT:{self.info["facilities"]["library"].get("rules")}"
                elif "borrowing" in user or "get books" in user or "book" in user :
                    return f"BOT:{self.info["facilities"]["library"].get("borrowing_policy")}"
                else:
                    return f"BOT:{self.info['facilities']['library'].get('introduction')}"
            else:
                return "BOT: I couldn't find that facility information. Please ask about a specific lab, the cafeteria, or the library."

                
        elif "teachers" in user or "ram" in user or "sita" in user or "hari" in user or "gita" in user or "sir" in user or "mam" in user or "he" in user.split() or "his" in user.split() or "him" in user.split() or "she" in user.split() or "her" in user.split():
            if "ram" in user:
                self.teacher_name = "ram" 
            elif "hari" in user:
                self.teacher_name = "hari"
            elif "sita" in user:
                self.teacher_name = "sita"
            elif "gita" in user:
                self.teacher_name = "gita"
                
            if "name" in user :
                self.information="name"
            elif  "subject" in user :
                self.information="subject"
            elif  "qualification" in user :
                self.information="qualification"
            elif  "department" in user :
                self.information="department"
            elif "about" in user or "introduction" in user:
                self.information="introduction"

            self.m=False
            for item in male_teacher:
                if item in user.split():
                    self.m=True
                break                #break use hunu parxa for more efficiency natra code last samma self.m ko value false pani huna sakxa
        
            self.f=False
            for item in female_teacher:
                if item in user.split():
                    self.f=True
                break

            if self.teacher_name is not None and self.information is not None and self.m == False and self.f == False :
                return f"{self.teacher(self.teacher_name,self.information)}"
            
            if self.m == True :
                if self.teacher_name == "ram" :
                    return f"{self.teacher(self.teacher_name,self.information)}"
                elif self.teacher_name == "hari":
                    return f"{self.teacher(self.teacher_name,self.information)}"
                else:
                    return f"Could not determine the pronoun. Please check your input."

        
            if self.f == True :
                    if self.teacher_name == "sita" :
                        return f"{self.teacher("sita",self.information)}"
                    elif self.teacher_name=="gita":
                        return f"{self.teacher("gita",self.information)}"
                    else:
                        return f"Could not determine the pronoun. Please check your input."
            else:
                return "BOT: Please specify a teacher and the information you want, such as their name, subject, qualification, department, or introduction."
                        
    
    # self.stream
        elif "stream" in user or "course" in user :
            if "about streams" in user or "about course" in user :
                return f"BOT:{self.info["streams"].get("introduction")}"
            elif "computer science" in user or "computer" in user or "cs" in user:
                return f"BOT:{self.info["streams"].get("computer_science")}"
            if"biology" in user or "bio" in user:
                return f"BOT:{self.info["streams"]["biology"].get("introduction")}"
            elif "math" in user :
                return f"BOT:{self.info["streams"]["biology"].get("biology_with_math")}"
            elif "social" in user :
                return f"BOT:{self.info["streams"]["biology"].get("biology_with_social")}"
            if "commerce" in user or "management" in user :
                return f"BOT:{self.info["streams"].get("commerce")}"
            elif "hotel" in user:
                return f"BOT:{self.info["streams"].get("hotel_management")}"
            else:
                return "BOT: I couldn't find that course information. Please ask about Computer Science, Biology, Commerce, or Hotel Management."

        elif "rule" in user or "rules" in user:
            if "all" in user or "about" in user or "college rules" in user or "college rule" in user:
                return f"BOT:{self.info["rules"].get("all_rules")}"
            elif "attendance" in user:
                return f"BOT:{self.info["rules"].get("attendance_rules")}"
            elif "clothing" in user or "uniform" in user:
                return f"BOT:{self.info["rules"].get("clothing_rules")}"
            elif "discipline" in user:
                return f"BOT:{self.info["rules"].get("discipline_rules")}"
            elif "mobile" in user or "phone" in user:
                return f"BOT:{self.info["rules"].get("mobile_phone_rules")}"
            else:
                return "BOT: I couldn't find that rule information. Please ask about attendance, uniform, discipline, mobile phones, or all college rules."
            
            # section ko lagi
            
        elif any(item in user for item in sections) or "section" in user :
            # Grade 11 - Morning Computer Science
            if "babbage" in user :
                return self.info["sections"]["11"]["morning_computer_science"]["babbage"]

            elif "curie" in user:
                return self.info["sections"]["11"]["morning_computer_science"]["curie"]

            elif "newton" in user:
                return self.info["sections"]["11"]["morning_computer_science"]["newton"]

            elif "pascal" in user or "29" in user:
                return self.info["sections"]["11"]["morning_computer_science"]["pascal"]


            # Grade 11 - Day Computer Science
            elif "neumann" in user:
                return self.info["sections"]["11"]["day_computer_science"]["neumann"]

            elif "planck" in user:
                return self.info["sections"]["11"]["day_computer_science"]["planck"]

            # Grade 11 - Morning Biology
            elif "franklin" in user or "33" in user: 
                return self.info["sections"]["11"]["morning_biology"]["franklin"]

            elif "darwin" in user or "34" in user:
                return self.info["sections"]["11"]["morning_biology"]["darwin"]

            elif "higgs" in user or "36" in user :
                return self.info["sections"]["11"]["morning_biology"]["higgs"]

            elif "ostwald" in user or "35" in user:
                return self.info["sections"]["11"]["morning_biology"]["ostwald"]

            elif "arrhenius" in user:
                return self.info["sections"]["11"]["morning_biology"]["arrhenius"]

            elif "henderson" in user:
                return self.info["sections"]["11"]["morning_biology"]["henderson"]

            elif "morgan" in user or "32" in user:
                return self.info["sections"]["11"]["morning_biology"]["morgan"]


            # Grade 11 - Day Biology
            elif "kelvin" in user:
                return self.info["sections"]["11"]["day_biology"]["kelvin"]

            elif "rutherford" in user:
                return self.info["sections"]["11"]["day_biology"]["rutherford"]

            elif "stephen" in user:
                return self.info["sections"]["11"]["day_biology"]["stephen"]

            elif "mendel" in user:
                return self.info["sections"]["11"]["day_biology"]["mendel"]


            # Grade 12 - Morning Computer Science
            elif "tesla" in user:
                return self.info["sections"]["12"]["morning_computer_science"]["tesla"]

            elif "einstein" in user:
                return self.info["sections"]["12"]["morning_computer_science"]["einstein"]

            elif "thomson" in user:
                return self.info["sections"]["12"]["morning_computer_science"]["thomson"]

            elif "millikan" in user:
                return self.info["sections"]["12"]["morning_computer_science"]["millikan"]

            elif "maxwell" in user:
                return self.info["sections"]["12"]["morning_computer_science"]["maxwell"]


            # Grade 12 - Day Computer Science
            elif "faraday" in user:
                return self.info["sections"]["12"]["day_computer_science"]["faraday"]


            # Grade 12 - Morning Biology
            elif "richet" in user:
                return self.info["sections"]["12"]["morning_biology"]["richet"]

            elif "wallace" in user:
                return self.info["sections"]["12"]["morning_biology"]["wallace"]

            elif "ivan" in user:
                return self.info["sections"]["12"]["morning_biology"]["ivan"]

            elif "linnaeus" in user:
                return self.info["sections"]["12"]["morning_biology"]["linnaeus"]

            elif "jacobus" in user:
                return self.info["sections"]["12"]["morning_biology"]["jacobus"]

            elif "dalton" in user:
                return self.info["sections"]["12"]["morning_biology"]["dalton"]


            # Grade 12 - Day Biology
            elif "lamarck" in user:
                return self.info["sections"]["12"]["day_biology"]["lamarck"]

            elif "lenz" in user:
                return self.info["sections"]["12"]["day_biology"]["lenz"]

            elif "pasteur" in user:
                return self.info["sections"]["12"]["day_biology"]["pasteur"]

            elif "galileo" in user:
                return self.info["sections"]["12"]["day_biology"]["galileo"]
            
            # Shared room numbers morning ani day
            
            # Room 16
            elif "16" in user.split():
                return """Room 16 is used by:
                1. Millikan - Grade 12, Morning, Computer Science
                2. Lamarck - Grade 12, Day, Biology"""

            # Room 17
            elif "17" in user.split():
                return """Room 17 is used by:
                1. Einstein - Grade 12, Morning, Computer Science
                2. Mendel - Grade 11, Day, Biology"""

            # Room 18
            elif "18" in user.split():
                return """Room 18 is used by:
                1. Maxwell - Grade 12, Morning, Computer Science
                2. Rutherford - Grade 11, Day, Biology"""

            # Room 20
            elif "20" in user.split():
                return """Room 20 is used by:
                1. Dalton - Grade 12, Morning, Biology
                2. Lenz - Grade 12, Day, Biology"""

            # Room 21
            elif "21" in user.split():
                return """Room 21 is used by:
                1. Thomson - Grade 12, Morning, Computer Science
                2. Stephen - Grade 11, Day, Biology"""

            # Room 22
            elif "22" in user.split():
                return """Room 22 is used by:
                1. Wallace - Grade 12, Morning, Biology
                2. Pasteur - Grade 12, Day, Biology"""

            # Room 23
            elif "23" in user.split():
                return """Room 23 is used by:
                1. Ivan - Grade 12, Morning, Biology
                2. Faraday - Grade 12, Day, Computer Science"""

            # Room 24
            elif "24" in user.split():
                return """Room 24 is used by:
                1. Jacobus - Grade 12, Morning, Biology
                2. Galileo - Grade 12, Day, Biology"""

            # Room 25
            elif "25" in user.split():
                return """Room 25 is used by:
                1. Neumann - Grade 11, Day, Computer Science
                2. Richet - Grade 12, Morning, Biology"""

            # Room 26
            elif "26" in user.split():
                return """Room 26 is used by:
                1. Planck - Grade 11, Day, Computer Science
                2. Linnaeus - Grade 12, Morning, Biology"""

            # Room 27
            elif "27" in user.split():
                return """Room 27 is used by:
                1. Kelvin - Grade 11, Day, Biologyhi
                2. Tesla - Grade 12, Morning, Computer Science"""

            # Room 28
            elif "28" in user.split():
                return """Room 28 is used by:
                1. Curie - Grade 11, Morning, Computer Science
                2. Pasteur - Grade 12, Day, Biology"""

            # Room 30
            elif "30" in user.split():
                return """Room 30 is used by:
                1. Arrhenius - Grade 11, Morning, Biology
                2. Lamarck - Grade 12, Day, Biology"""

            # Room 31
            elif "31" in user.split():
                return """Room 31 is used by:
                1. Henderson - Grade 11, Morning, Biology
                2. Lenz - Grade 12, Day, Biology"""

            # Room 37
            elif "37" in user.split():
                return """Room 37 is used by:
                1. Babbage - Grade 11, Morning, Computer Science
                2. Faraday - Grade 12, Day, Computer Science"""

            # Room 38
            elif "38" in user.split():
                return """Room 38 is used by:
                1. Newton - Grade 11, Morning, Computer Science
                2. Galileo - Grade 12, Day, Biology""" 
            else:
                return "BOT: I couldn't find that section or room. Please provide a section name or room number."
        
        # elif "facebook" in user or "class 11 group" in user :
        #     return f"BOT:{webbrowser.open('........')}"
        
    
        else:
            return "BOT: Sorry, I couldn't understand your question. Could you please rephrase it?"
            
            
            
            

# ---------------------------------------------------------
# Flask website
# Your existing collegebot class above remains the chatbot.
# ---------------------------------------------------------

app = Flask(__name__)
app.secret_key = "change-this-secret-key-for-your-own-project"

# One chatbot instance for this local learning project.
bot = collegebot()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}
    question = data.get("message", "").strip()

    if not question:
        return jsonify({"reply": "Please type a question first."}), 400

    try:
        # Keep your Gemini input correction.
        corrected_question = geminianswer(question).strip().lower().replace("?", "")
        reply = bot.answer(corrected_question)

        # Remove the old prefix and normalize multiline answers for chat display.
        if isinstance(reply, str) and reply.startswith("BOT:"):
            reply = reply[4:]
        if isinstance(reply, str):
            reply = " ".join(line.strip() for line in reply.splitlines() if line.strip())

        return jsonify({
            "question": question,
            "reply": str(reply),
            "corrected_question": corrected_question
        })

    except Exception as error:
        app.logger.exception("Could not process chatbot question")
        return jsonify({
            "reply": "Sorry, something went wrong while processing your question. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
