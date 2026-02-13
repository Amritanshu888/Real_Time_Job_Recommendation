import os ## To load the API Key
from dotenv import load_dotenv
from apify_client import ApifyClient

load_dotenv()

apify_client = ApifyClient(os.getenv("APIFY_API_TOKEN"))

## Now we need to create two functions one for linkedin jobs and other for the naukri jobs
# Fetch LinkedIn jobs based on search query and location
def fetch_linkedin_jobs(search_query, location = "india", rows=60): # Rows = 60 means i want to see 60 jobs as suggestions
    run_input = {
        "title": search_query,
        "location": location,
        "rows": rows,  ## How many Jobs u are looking for
        "proxy": {
            "useApifyProxy": True,
            "apifyProxyGroups": ["RESIDENTIAL"],
        }
    }
    run = apify_client.actor("BHzefUZlZRKWxkTck").call(run_input=run_input) ## We got this code from Apify, How we got is mentioned in the Intro.md file, read it to know
    ## The above id is basically a actor id which was there in the code which we got from Apify.
    jobs = list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
    return jobs

# Fetch Naukri jobs based on search query and location
def fetch_naukri_jobs(search_query, location = "india", rows=60): # Rows = 60 means i want to see 60 jobs as suggestions
    ## The same way we can do for Naukri, search the tool in apify and then get the code to use it, follow the same step like
    # how we did in linkedin job fetching, steps are mentioned in Intro.md file.
    ## Steps: Search for Naukri Scrapper in Apify, click and open it, on the top right we have "API" click on it, then click on
    # API Clients, there u have the code for python.
    run_input = {
        "keyword": search_query,
        "maxJobs": 60,
        "freshness": "all",
        "sortBy": "relevance",
        "experience": "all",
    }
    run = apify_client.actor("alpcnRV9YI9lYVPWk").call(run_input=run_input) ## The actor id we are getting from the code which we are getting from the Apify
    jobs = list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
    return jobs