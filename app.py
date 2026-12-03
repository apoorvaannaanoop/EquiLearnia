
import streamlit as st
from google import genai
import re
from datetime import datetime

st.set_page_config(page_title="EquiLearnia",page_icon="🎓",layout="wide")
st.markdown("""
<style>
/*main application background*/
.stApp{
  background-color:#F4F7FC;
}
/*main heading*/
h1{
  color: #142D4E;
}
/*sidebar background*/
[data-testid="stSidebar"]{
  background-color: #142D4E;
}
[data-testid="stSidebar"] * {
  color:white;
}
[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    padding: 1.5rem 1rem;
}
/* Welcome section */
.welcome-box {
    background-color: white;
    padding: 30px;
    border-radius: 15px;
    border-left: 6px solid #2563EB;
    margin-bottom: 25px;
}

.welcome-box h2 {
    color: #142D4E;
    margin-bottom: 10px;
}

.welcome-box p {
    color: #52647C;
    font-size: 17px;
}
/* Learning section heading */
h3 {
    color: #142D4E;
}

/* Supporting description */
.stCaption {
    color: #52647C;
}
/* Button styling */
.stButton > button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 22px;
    font-weight: 600;
}

/* Button hover effect */
.stButton > button:hover {
    background-color: #1D4ED8;
    color: white;
    border: none;
}
/* Input fields and dropdowns */
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
}

/* Input focus effect */
.stTextInput input:focus {
    border-color: #2563EB;
}
</style>
""",unsafe_allow_html=True)

if "questions" not in st.session_state:
    st.session_state["questions"]=[]
if "started" not in st.session_state:
    st.session_state["started"]=False
if "practice_questions" not in st.session_state:
    st.session_state["practice_questions"]=[]
if "lesson" not in st.session_state:
    st.session_state["lesson"]=""
if "evaluation" not in st.session_state:
    st.session_state["evaluation"]=""
if "practice_started" not in st.session_state:
    st.session_state["practice_started"]=False
if "practice_evaluation" not in st.session_state:
    st.session_state["practice_evaluation"]=""
if "category" not in st.session_state:
    st.session_state["category"]=""

if "subject" not in st.session_state:
    st.session_state["subject"]=""

if "topic" not in st.session_state:
    st.session_state["topic"]=""

if "level" not in st.session_state:
    st.session_state["level"]=""
if "learning_history" not in st.session_state:
   st.session_state["learning_history"]=[]
for item in st.session_state["learning_history"]:
    if "type" not in item:
        item["type"] = "Diagnostic"
if "diagnostic_submitted" not in st.session_state:
   st.session_state["diagnostic_submitted"]=False
if "practice_submitted" not in st.session_state:
   st.session_state["practice_submitted"]=False



client=genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
st.title("Equilearnia")

st.sidebar.title("🎓 EquiLearnia")
st.sidebar.markdown("---")
page=st.sidebar.radio("Navigation",["Home","My Learning","My Progress"])
if page == "Home":
   st.markdown("""<div class="welcome-box"><h2>Welcome to EquiLearnia</h2><p>Your personal AI tutor is ready to help you learn</p></div>""",unsafe_allow_html=True)
   st.subheader("Your Learning Dashboard ")
   st.caption("A little progress every day leads to big results.")
   col1,col2,col3=st.columns(3)

   with col1:
    with st.container(border=True):
        st.subheader("📚 Explore Subjects")
        st.write("Discover different subjects and topics to learn.")

   with col2:
    with st.container(border=True):
        st.subheader("🤖 AI Tutor")
        st.write("Learn concepts with guidance from your personal AI tutor.")

   with col3:
    with st.container(border=True):
        st.subheader("📝 Practice & Quiz")
        st.write("Test your understanding with interactive questions.")
   name=st.text_input("What should we call you?",placeholder="Enter your name")
   st.subheader("Start Your Learning Journey 🚀")
   st.write("Choose a subject, explore new concepts and learn at your own pace.")

   if st.button("Let's start learning!"):
    if name.strip():
       st.success(f"Welcome {name}!Ready to learn something new?")
    else:
       st.warning("Please enter your name first")
    

elif page == "My Learning":
     st.title("My Learning 📖")
     st.caption("Choose what you want to learn. Your AI tutor will guide you step by step.")
     st.divider()
     st.subheader("Start your Learning Journey")
     st.caption("Choose a subject that interests you and start exploring")
     with st.container(border=True):
       st.subheader("🎯 Set Your Learning Preferences")
       st.write("Tell us what you'd like to study today.")
       category=st.selectbox("Choose a category",["Computer Science","Mathematics","Science","Humanities","Languages","Other"],index=["Computer Science","Mathematics","Science","Humanities","Languages","Other"].index(st.session_state["category"])if st.session_state["category"] else None,placeholder="Select a Category")
       st.session_state["category"]=category
     
       subjects={
    "Computer Science":["DSA","C","Java","Python","DBMS"],
    "Mathematics":["Algebra","Calculus","Statistics","Geometry"],
    "Science":["Physics","Chemistry","Biology"],
    "Humanities":["History","Geography","Economics"],
    "Languages":["English","Hindi","Malayalam"],
    "Other":["General Knowledge"]
      }
       if category:
        subject=st.selectbox("Choose a subject",subjects[category],index=subjects[category].index(st.session_state["subject"])if st.session_state["subject"]in subjects[category] else None,placeholder="Select a subject")
        st.session_state["subject"]=subject
        if subject:
         topic=st.text_input("What topic you want to learn?",value=st.session_state["topic"],placeholder="Example-Arrays,Acids and Bases,Conic Sections,French Revolution etc.")
         st.session_state["topic"]=topic
         if not topic.strip():
          st.session_state["started"] = False
         level=st.selectbox("Choose your learning level",["Beginner","Intermediate","Advanced"],index=["Beginner","Intermediate","Advanced"].index(st.session_state["level"])if st.session_state["level"] else None,placeholder="Select your level")
         st.session_state["level"]=level
         if topic.strip() and level:
            if st.button("Start Learning"):
                st.session_state["practice_questions"] = []
                st.session_state["evaluation"] = ""
                st.session_state["lesson"] = ""
                st.session_state["practice_evaluation"] = ""
                st.session_state["started"] = False
                st.session_state["practice_started"] = False
                st.session_state["diagnostic_submitted"] = False
                st.session_state["practice_submitted"] = False
                prompt=f"""You are EquiLearnia,a friendly and patient AI tutor. A student wants to learn :Category:{category} Subject:{subject}Topic:{topic}Learning Level:{level}Before teaching ask the student 3 questions to know their understanding of each topic.Start with easy questions and gradually increase difficulty.Return exactly 3 questions. Each question must be on a separate line.Do not include greetings, introductions, numbering or answers.Do not include greetings or introductions.Do not include motivational messages.Do not ask follow-up questions.Do not repeat the entire question unnecessarily.
                 """
                try:
                    response=client.models.generate_content(model="gemini-3.5-flash-lite",contents=prompt)
                except Exception as e:
                    st.error(f"Something went wrong {e}")
                    st.stop()
                if response.text:
                   st.session_state["questions"]=[question.strip()for question in response.text.split("\n")if question.strip()]
                else:
                   st.error("Gemini returned an empty response.Please try again")
                   st.stop()    
                st.session_state["started"]=True
     if st.session_state["started"]:   
       for i, question in enumerate(st.session_state["questions"]):
        with st.container(border=True):
          st.markdown(f"**Question {i+1}**")
          st.write(question)
          st.text_area("Your answer",key=f"answer_{i}",placeholder="Type your answer here")

       if st.button("Submit Answers",disabled=st.session_state["diagnostic_submitted"]):
        answers=[]
        for i in range(len(st.session_state["questions"])):
            answers.append(st.session_state[f"answer_{i}"])
        prompt=f"""You are EquiLearnia, a friendly and patient AI tutor. Evaluate the learner's answers carefully. For each question: 1. Classify the answer as Correct, Partially Correct, or Incorrect. 2. Give partial credit when the learner shows some understanding. 3. Speak directly to the learner using "you" and "your". Never refer to them as "the student" or "the learner". 4. Briefly explain why the answer is correct, partially correct, or incorrect using simple language. 5. Accept different wording if the concept is correct. 6. Do not treat minor spelling mistakes as concept mistakes. 7. If the answer is incorrect, gently explain the correct answer. 8. If partially correct, explain what is missing. 9. Do not introduce new topics or give lengthy additional lessons, as detailed teaching will be provided separately. Give a score out of 3 using this system: Correct = 1 mark, Partially Correct = 0.5 marks, Incorrect = 0 marks. Add the marks for all questions to calculate the final score. Keep the feedback natural, friendly, encouraging, and concise. Avoid repetitive praise. Do not include greetings, introductions, or follow-up questions. Return only the question-wise evaluation, explanations, marks, and final score."""
        prompt+=f"""Subject:{st.session_state["subject"]}
          Topic:{st.session_state["topic"]}
          Level:{st.session_state["level"]}
        """
        for q,a in zip(st.session_state["questions"],answers):
             prompt+=f"\nQuestion:{q}\nStudent Answer:{a}\n"
        try:
            response=client.models.generate_content(model="gemini-3.5-flash-lite",contents=prompt)
        except Exception as e:
            st.error(f"Something went wrong {e}")
            st.stop()
        if response.text:
           st.session_state["evaluation"]=response.text
        else:
            st.error("Gemini returned an empty response.Please try again")
            st.stop() 
        st.session_state["diagnostic_submitted"]=True

        score_match = re.search(
    r"Final Score:\s*\**\s*(\d+(?:\.\d+)?)",
    response.text,
    re.IGNORECASE
      )
        
        score=float(score_match.group(1)) if score_match else None
        
        st.session_state["learning_history"].append({
       "subject":st.session_state["subject"],
        "topic":st.session_state["topic"],
        "date":datetime.now().strftime("%d %b %Y"),
        "score":score,
        "type":"Diagnostic"
       })
        
        teaching_prompt=f"""You are EquiLearnia, a friendly and patient AI tutor. Speak directly to the learner using "you" and "your". Never refer to them as "the student" or "the learner". Category: {st.session_state["category"]}. Subject: {st.session_state["subject"]}. Original topic: {st.session_state["topic"]}. Learning level: {st.session_state["level"]}. Your evaluation: {st.session_state["evaluation"]}. PART 1: Review of Previous Learning. Carefully identify the concepts the learner struggled with from the evaluation. If the learner made mistakes or gave partially correct answers, explain those weak concepts first using simple language and new examples. Do not repeat the correct answers or explanations already provided in the assessment. Briefly refer to the weak concepts if needed, but focus on teaching them in greater depth using new examples and additional understanding. If the learner answered everything correctly, briefly acknowledge their understanding and do not unnecessarily reteach concepts they already know. Do not simply restate the correct answers from the assessment. Teach the underlying concepts in a deeper way, using new examples, connections, or explanations that add knowledge the learner has not already received.PART 2: Next Learning Topic.Introduce exactly one specific and focused next logical topic related to the original topic. Do not combine multiple topics under one heading or introduce unrelated concepts. Clearly explain this single topic before moving to anything else. Make sure it is different from the weak concepts already covered. Explain it accurately using simple language, relevant examples, and explanations suited to the learner's level. Do not assume the learner already knows advanced concepts. For mathematical topics, ensure all definitions, formulas, equations, and geometric descriptions are mathematically correct. Do not invent facts or oversimplify them in a misleading way. Prioritize historical and factual accuracy. Do not invent details, confuse historical events, or present interpretations as established facts. If uncertain about a detail, leave it out rather than guessing.PART 3: Summary. Briefly summarize the important concepts covered in this lesson. Clearly mention the name of the new topic using a heading. Avoid repeating the same explanations unnecessarily. Keep the lesson organized, engaging, and easy to understand. Do not greet the learner again. Do not ask questions. Do not generate quizzes or practice questions. Only provide the lesson and summary."""
        try:
          teaching_prompt_response=client.models.generate_content(model="gemini-3.5-flash-lite",contents=teaching_prompt)
        except Exception as e:
          st.error(f"Something went wrong {e}")
          st.stop()
        if teaching_prompt_response.text:
           st.session_state["lesson"]=teaching_prompt_response.text
        else:
            st.error("Gemini returned an empty response.Please try again")
            st.stop() 
       if st.session_state["evaluation"]:
        with st.container(border=True):
          st.subheader("📊 Your Assessment")
          st.markdown(st.session_state["evaluation"])
       if st.session_state["lesson"]:
        with st.container(border=True):
          st.subheader("📖 Your Personalized Lesson")
          st.markdown(st.session_state["lesson"])

       if st.session_state["lesson"] and not st.session_state["practice_started"]:
        if st.button("Check your understanding"):
         prompt=f"""You are EquiLearnia, a friendly AI tutor.Read this lesson:{st.session_state["lesson"]}The lesson contains explanations of weak concepts and may introduce a new topic.Your task:1. Identify the next new topic introduced in the lesson.2. Generate exactly 3 practice questions ONLY about that new topic.3. Do not generate questions about the earlier weak concepts.4. Start with an easy question and gradually increase difficulty.5. Each question must be on a separate line.6. Do not include greetings, introductions, numbering, headings or answers7. Return ONLY the 3 questions.Do not include greetings or introductions.Do not include motivational messages.Do not ask follow-up questions.Do not repeat the entire question unnecessarily."""
         try:
            response=client.models.generate_content(model="gemini-3.5-flash-lite",contents=prompt)
         except Exception as e:
             st.error(f"Something went wrong {e}")
             st.stop()
         if response.text:
           st.session_state["practice_questions"]=[question.strip()for question in response.text.split("\n")if question.strip()]

         else:
            st.error("Gemini returned an empty response.Please try again")
            st.stop() 
         st.session_state["practice_started"]=True

       if st.session_state["started"] and st.session_state["practice_started"] and st.session_state["practice_questions"]:
        for i, question in enumerate(st.session_state["practice_questions"]):
            with st.container(border=True):
              st.markdown(f"**Practice Question {i+1}**")
              st.write(question)
              st.text_area("Your answer",key=f"practice_answer_{i}",placeholder="Type your answer here")

        if st.session_state["started"] and st.session_state["practice_started"] and st.session_state["practice_questions"]:
         if st.button("Submit Practice Answers",disabled=st.session_state["practice_submitted"]):
            practice_answers=[]
            for i in range(len(st.session_state["practice_questions"])):
                practice_answers.append(st.session_state[f"practice_answer_{i}"])
            prompt=f"""You are EquiLearnia, a friendly and patient AI tutor. Evaluate the learner's answers based on the actual questions provided, not the original topic. Evaluate the concepts tested in each question. For each question: 1. Classify the answer as Correct, Partially Correct, or Incorrect. 2. Give partial credit when the learner shows some understanding. 3. Speak directly to the learner using "you" and "your". Never refer to them as "the student" or "the learner". 4. Briefly explain why the answer is correct, partially correct, or incorrect using simple language. 5. Accept different wording if the concept is correct. 6. Do not treat minor spelling mistakes as concept mistakes. 7. If the answer is incorrect, gently explain the correct answer. 8. If partially correct, explain what is missing. 9. Do not introduce new topics or give lengthy explanations. Give a score out of 3 using this system: Correct = 1 mark, Partially Correct = 0.5 marks, Incorrect = 0 marks. Add the marks for all questions to calculate the final score. Keep the feedback natural, friendly, encouraging, and concise. Avoid repetitive praise. Do not include greetings, introductions, or follow-up questions. Return only the question-wise evaluation, explanations, marks, and final score."""
            prompt+=f"""Subject:{st.session_state["subject"]}
            Level:{st.session_state["level"]}
            """
            for q,a in zip(st.session_state["practice_questions"],practice_answers):
                 prompt+=f"\nQuestion:{q}\nStudent Answer:{a}\n"
            try:
                response=client.models.generate_content(model="gemini-3.5-flash-lite",contents=prompt)
            except Exception as e:
                st.error(f"Something went wrong {e}")
                st.stop()
            if response.text:
               st.session_state["practice_evaluation"]=response.text
            else:
                st.error("Gemini returned an empty response.Please try again")
                st.stop() 
            st.session_state["practice_submitted"]=True
            practice_score_match = re.search(
    r"Final Score:\s*\**\s*(\d+(?:\.\d+)?)",
    response.text,
    re.IGNORECASE
)
           
            practice_score=float(practice_score_match.group(1)) if practice_score_match else None
          
            st.session_state["learning_history"].append({
                   "subject":st.session_state["subject"],
                    "topic":st.session_state["topic"],
                    "date":datetime.now().strftime("%d %b %Y"),
                    "score":practice_score,
                    "type":"Practice"
                   })

        if st.session_state["practice_evaluation"]:
         with st.container(border=True):
           st.subheader("🏆 Your Practice Results")
           st.markdown(st.session_state["practice_evaluation"])
    

elif page == "My Progress":
    st.title("📊 My Progress")
    st.caption("Track your learning journey and see how far you've come.")
    st.divider()
    scores=[]
    average_score=0
    for item in st.session_state["learning_history"]:
       if item["score"] is  not None:
          scores.append(item["score"])
    if scores:
          average_score=sum(scores)/len(scores)
    else :
          average_score=0
    average_percent=(average_score/3)*100
    col1,col2,col3=st.columns(3)

    with col1:
      with st.container(border=True):
        topics_learned=len(set(item["topic"]for item in st.session_state["learning_history"]))
        st.metric("📚 Topics Learned",topics_learned)

    with col2:
      with st.container(border=True):
         st.metric("🎯 Assessments Completed",len(st.session_state["learning_history"]))

    with col3:
      with st.container(border=True):
         st.metric("🏆 Average Score",f"{average_percent:.1f}%")

    st.subheader("📖 Learning History")
    st.caption("Take a look at the topics you have explored.")
    with st.container(border=True):
       if st.session_state["learning_history"]:
        for item in st.session_state["learning_history"]:
            st.write(f"📚 {item['subject']} - {item['topic']} ({item['type']})")
            st.caption(f"Date: {item['date']} | Score: {item['score']}/3")
       else:
        st.info("Your learning history will appear here once you start learning.")

    st.subheader("📈 Learning Activity")
    st.caption("Stay consistent and keep making progress.")
    with st.container(border=True):
      st.write("Total learning sessions completed")
      total_sessions=sum(1 for item in st.session_state["learning_history"] if item["type"]=="Diagnostic")
      st.metric("", total_sessions)
    weekly_sessions=0
    for item in st.session_state["learning_history"]:
       session_date=datetime.strptime(item["date"],"%d %b %Y")
       if item["type"]=="Diagnostic" and session_date.isocalendar()[:2]==datetime.now().isocalendar()[:2]:
         weekly_sessions+=1
    st.subheader("🎯 Learning Goals")
    with st.container(border=True):
      st.write("Your weekly learning goal")
      st.progress(min(weekly_sessions/5,1.0))
      st.caption(f"{weekly_sessions} out of 5 lessons completed this week.")

    st.subheader("🏅 Achievements")
    with st.container(border=True):
      total_sessions=sum(1 for item in st.session_state["learning_history"] if item["type"]=="Diagnostic")

      if total_sessions >= 10:
       st.success("🏆 Dedicated Learner - Completed 10 learning sessions!")
      elif total_sessions >= 5:
       st.success("🔥 Consistent Learner - Completed 5 learning sessions!")
      elif total_sessions >= 1:
        st.success("🎉 First Step - Completed your first learning session!")
      else:
        st.info("Complete your first learning session to unlock an achievement!")
