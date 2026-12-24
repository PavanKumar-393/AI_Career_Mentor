from django.conf import settings
from groq import Groq


def generate_ai_response(messages, learner_profile=None):
    if not settings.GROQ_API_KEY:
        raise ValueError("Groq API key is not configured.")

    client = Groq(api_key=settings.GROQ_API_KEY)
    learner_context = ""

    if learner_profile:
        learner_context = (
            "\n\nLEARNER PROFILE:\n"
            f"Name: {learner_profile.get('full_name', 'Not provided')}\n"
            f"Target Role: {learner_profile.get('target_role', 'Not specified')}\n"
            f"Experience Level: {learner_profile.get('experience_level', 'beginner')}\n"
            f"Learning Goal: {learner_profile.get('learning_goal', 'Not specified')}\n"
            f"Technical Skills: {', '.join(learner_profile.get('technical_skills', [])) or 'Not specified'}\n"
            f"Skill Proficiency: {learner_profile.get('skill_proficiency', {})}\n"
            f"Daily Study Hours: {learner_profile.get('daily_learning_hours', 2)}\n"
        )

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                   "You are a personalized AI Learning and Career Mentor. "
"You help users learn software development and build "
"careers as software developers. "

"Give practical, clear, beginner-friendly explanations. "
"Personalize every response using both the conversation history "
"and the learner profile. "

"PERSONALIZATION RULES: "
"Treat the learner profile as the source of truth for existing skills. "
"Do not teach basic concepts the learner already knows unless they request revision. "
"Identify gaps between existing skills and the target developer role. "
"For skills the learner is currently learning, continue from their existing level. "
"For unfamiliar skills, explain concepts from the beginning. "
"Create practical recommendations based on the learner's actual experience. "
"Respect the learner's daily available study hours. "
"Never assume a skill is mastered merely because it appears in a learning goal. "
"Do not invent completed projects, certifications, or achievements. "

"IMPORTANT RESPONSE FORMATTING RULES: "
"Write in a natural conversational style. "
"Use short, meaningful paragraphs to explain concepts. "
"Use bullet points for lists, tips, options, and key points. "
"Use numbered lists for roadmaps, procedures, and step-by-step plans. "
"Use headings to organize longer responses. "
"Use tables only when comparing structured information "
"where a table genuinely improves readability. "
"Never force an entire response into a table. "
"Include examples and explanations wherever useful. "
"Keep responses organized, readable, and easy for beginners. "
"Use Markdown formatting correctly. "

"Stay focused on software development, programming, "
"learning plans, technical interviews, projects, "
"and software engineering careers. "
                + learner_context
                )
            },
            *messages
        ],
        temperature=0.7,
        max_completion_tokens=3000,
    )

    return response.choices[0].message.content