## LinkedIn gives Job Recommendation based on ur Profile
- Linkedin does analysis on ur profile based on that it will extract some keywords(profile data) and those data they will be utilizing to give u this job recommendations.
- Now we will be building similiar kind of application.
- User can upload there resume and based on ur resume it will give u different different job recommendation.
- To get the job recommendation we will be using this linkedin and we will be using Naukri.

- There is the API called Apify API.
- This Apify API provides lots of API related to different different platforms like if u are looking for lets say linkedin, job search api so u will be getting it inside this Apify.
- Let's say u want to extract the job from naukri so u will be getting API inside this Apify.
- If u want to extract TikTok Data, Google Maps Data, Instagram Scrapper, Amazon Scrapper so all kinds of API are available inside this so let's say from this single platform u can access different different platforms.
- For our project we will be using this amazing platform called apify and with the help of that we will be fetching the jobs from the linkedin and naukri platform.
- Now if u want u can also add different different job providing platform. ---> From there also u can get real time job updates and then u can use this inside ur project.
- Here we will use linkedin and naukri to get the job details
- And recommendation we will give based on the user's profile, based on the user skills, interest we will get all of the keywords from the user resume and w.r.t that we will give the job recommendations. For this we will be utilizing the LLM.
- Later we can convert this into a MCP tool and integrate it with different different clients to use it.
- I m also going to give the summary of the user profile. Then it will also give the skills gap and missing areas so that they can improve and i m also going to show the future roadmaps and preparation strategy.
- So this thing i will update inside this particular project.

## Project Architecture(Steps we are following to make the Project)
- Profile wise actually user will be using there resumes. We can also upgrade this project like later on we can give another option like user can give there linkedin profile link/github profile link. Linkedin is better as in linkedin u have all of ur profiles. User will update the linkedin profile, and u have to extract u have to scrap all of the data like there is skills, education, that u have to extract and build the system.
- As of now we will be using resume as a profile.


- Here user will upload one resume, the first thing we have to extract the data from resume(we will write a fnction to extract the data from resume).
- Then we will be using something called LLM and we will pass all of this resume data to the LLM and here we will give different different prompt, the first prompt we will be giving give me the entire summary of the user profile so this will give u the user summary.
- Then i m also going to get some skill gap and missing areas, then next thing we will get the future roadmap and preparation strategy.
- These are the info i will get based on my resume from my LLM.
- Another important thing we will be getting will be keywords(job keywords) -----> Skills Section in ur Resume ----> Extracts those keywords to identify different kinds of jobs from these keywords from linkedin and naukri.
- Based on the keywords actually we will try to give the recommendation.
- Once we get job key-words we will be using this Apify API for linkedin jobs and naukri jobs.
- Keywords we will try to pass in both places linkedin jobs and naukri jobs(and here actually it is using API) ---> It will use API to extract the job information from linkedin/naukri and once it gets all the jobs based on my profile it will give me list of the jobs.
- This is the entire architecture for our project.

- After converting this project into a MCP tool i will be using a MCP inspector to test the particular tool, and later on u can also add this in a claude desktop, or u can use ur custom client to use this particular server.

- Initialize the project: uv init

## Initializing Virtual Environment using UV
- uv venv  ---> Initialize virtual environment 
- .venv\Scripts\activate ----> Command to activate the virtual environment
- uv add -r requirements.txt ----> To install the requirements.txt

## Note
- Apify API Key Automatically gets created on sign in(use ur google account to sign in)
- Sign in on Apify using ur google account to get the API Key.
- On the Apify Home Page click on Settings there u will have something called as API and Integrations, under this u will have ur API Key/Access Token, copy and save it.

- How to get the python code for using the Tools available on Apify using ur API.
- We have searched for the tool linkedin jobs scrapper, there u want the python code to use this tool using API
- Click on this tool/select this tool, there on the top right u have something called as API click on it, then there u click on API Clients, now u will get the code in multiple formats like Node Js and Python, select python u will get the python code to use this tool(available on Apify), using API. There above u also have manage tokens from where u can see and manage ur API Tokens.
- This same python code is being used in the helper.py file in the fetch_linkedin_jobs function