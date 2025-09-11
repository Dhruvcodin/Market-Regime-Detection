I have used Gemini API 
I  was  not able to login through google account so i have used an api key and I have attached the key in .env file and have used it other python files

SO IN TOTAL THERE ARE 4 SCRIPTS:

llm_call.py

pdf_reader.py

weather_mcp.py

client_agent.py

The first two files are are in level 1  and the other 2 files are in level 2 

for running each scripts :

open the scripts in python 
make sure to have installed google generative ai pypdf for pdf reader FastMCP as these are necessesary for running the scripts 

yopu can install them by the command :
uv pip install google-generativeai
uv pip install pypdf
uv pip install fastmcp

after that run the script in dedicated terminal

just make sure to have a virtual environment create it on vs code and then activate it i have created named agentic-ai-project 

how to know that whether you are in a virtual environment :
before your home directory you will be able to see (your environment) 

for example,(agentic-ai-project) rohit@Dhruvs-MacBook-Air agentic-ai-project % here (agentic-ai-project) is the virtual environment

INPUTS/OUTPUTS 

LLM CALL

INPUT : What are the prons and cons of studying mechanical engineering at Bits Hyderabad ?

OUTPUT :**Pros:**

*   **BITS Reputation & Brand Value:**
    *   BITS (Birla Institute of Technology and Science) is a well-respected and recognized brand in India for engineering education. While BITS Hyderabad is relatively newer than the Pilani campus, it still benefits from the overall BITS brand, which can be a significant advantage in the job market.
    *   The BITS tag opens doors to internships, placements, and higher education opportunities both in India and abroad.
*   **Curriculum & Pedagogy:**
    *   **Flexible Curriculum:** BITS is known for its flexible curriculum. You usually have a wide range of electives you can choose from, allowing you to tailor your studies to your specific interests within mechanical engineering or even explore interdisciplinary areas.
    *   **Emphasis on Practical Learning:** BITS emphasizes hands-on learning through lab work, projects, and workshops. This helps students develop practical skills and apply theoretical knowledge.
    *   **Continuous Evaluation:** The evaluation system is continuous and comprehensive, involving quizzes, assignments, mid-semester exams, and end-semester exams. This promotes consistent learning and reduces the pressure of a single high-stakes exam.
*   **Faculty:**
    *   BITS Hyderabad generally has a good faculty with qualified professors. Many faculty members have PhDs from reputable institutions and have research experience.
    *   The faculty-student ratio is typically reasonable, allowing for more personalized attention.
*   **Infrastructure:**
    *   BITS Hyderabad has modern infrastructure, including well-equipped labs, classrooms, a library, and computing facilities. The campus is generally well-maintained and provides a good learning environment.
    *   The campus usually has good hostel facilities and sports infrastructure.
*   **Placements:**
    *   BITS Hyderabad has a decent placement record, especially for core branches like Mechanical Engineering. Many companies visit the campus for recruitment, offering good opportunities to graduates.
    *   The Career Services department at BITS helps students with resume building, interview preparation, and networking.
*   **Location:**
    *   Hyderabad is a major IT and industrial hub, which provides good exposure to the industry and opportunities for internships and projects.
    *   Hyderabad is a relatively cosmopolitan city with a good quality of life.
*   **Culture:**
    *   BITS Hyderabad has a vibrant campus culture with various clubs, organizations, and events. This provides students with opportunities to develop their soft skills, network, and pursue their interests.
*   **Dual Degree Option (Potentially):**  While not always guaranteed and subject to academic performance, BITS allows students to potentially pursue a dual degree, which can broaden their skillset and career prospects.  Check the latest BITS Hyderabad policies on dual degrees.

**Cons:**

*   **Fees:**
    *   BITS is a private institution, and the fees are relatively high compared to government-funded colleges. This can be a significant financial burden for some students. (Ensure you check the latest fee structure on the BITS Hyderabad website).
*   **Competition:**
    *   BITS attracts bright students from all over India, so the academic competition can be intense. This can be challenging for some students.
*   **Workload:**
    *   The curriculum at BITS is demanding, and the workload can be heavy. Students need to be disciplined and organized to manage their time effectively.
*   **Newer Campus:**
    *   Compared to BITS Pilani, BITS Hyderabad is a relatively newer campus. While it has good infrastructure, it may not have the same level of established alumni network and industry connections as the older campus. However, the Hyderabad campus is quickly building its own strong network.
* **Mechanical Engineering Specific (Potential):**
    * **Placement Trends:** While BITS Hyderabad generally has good placements, the placement percentage and average salary for Mechanical Engineering might be slightly lower compared to Computer Science or other IT-related branches. This is a general trend across many engineering colleges, as the IT sector is currently booming.
    * **Core Industry Focus:** Hyderabad is more known for its IT and pharmaceutical industries. While there are mechanical engineering-related industries in the region, the opportunities might not be as abundant as in cities with a strong manufacturing base.
* **Subjectivity:** Some people find the strict grading system to be a negative aspect.

**Before making a decision, consider the following:**

*   **Your Interests:** Are you genuinely passionate about mechanical engineering? This is crucial for success and satisfaction in your studies.
*   **Your Career Goals:** What kind of job do you want after graduation? Research the companies that recruit from BITS Hyderabad for Mechanical Engineering and see if their roles align with your interests.
*   **Your Financial Situation:** Can you afford the fees at BITS Hyderabad without taking on excessive debt? Explore scholarship options and financial aid programs.
*   **Compare with Other Options:** Compare BITS Hyderabad with other engineering colleges you are considering, based on factors such as curriculum, faculty, placements, fees, and location.
*   **Talk to Alumni:** Try to connect with alumni of BITS Hyderabad, especially those who studied Mechanical Engineering. They can provide valuable insights into the program and the overall student experience.
*   **Visit the Campus:** If possible, visit the BITS Hyderabad campus to get a feel for the environment and talk to current students and faculty.

In conclusion, studying Mechanical Engineering at BITS Hyderabad can be a good option for students who are academically strong, passionate about the field, and can afford the fees. The BITS brand, flexible curriculum, good infrastructure, and decent placement record can provide a solid foundation for a successful career. However, be aware of the high workload, competition, and the potentially lower placement percentage and average salary for Mechanical Engineering compared to IT-related branches. Carefully weigh the pros and cons and make an informed decision based on your individual circumstances.


PDF READER:

INPUT : /Users/rohit/agentic-ai-project/Agentic_Challenge/agentic_ai_project/agentic-ai-project/level 1/Level 1/Document.pdf"

OUTPUT : This document outlines the first round of a quantitative finance team induction, focusing on creating five different stock weighting strategies using OHLC market data of 20 stocks. Participants are provided with training data (3500 days) and a cross-validation dataset (500 days) and must develop and implement the strategies in a provided notebook, adhering to specific instructions and output formats. The strategies involve calculating weights based on various factors like weekly returns, moving averages, rate of change, support/resistance levels, and a %K metric. Submissions are evaluated based on the performance of the strategies (60%) and code quality/clarity (40%), and AI-generated submissions are strictly prohibited.


WEATHER & MCP SERVER:

INPUT:"Is it raining in Hyderabad today?"


OUTPUT: Agent says: The weather is sunny with an average temperature of 30°C.