import requests
from requests.auth import HTTPBasicAuth

from config import (
    JIRA_EMAIL,
    JIRA_API_TOKEN,
    JIRA_DOMAIN,
)


def get_myself():
    url = f"https://{JIRA_DOMAIN}.atlassian.net/rest/api/3/myself"

    response = requests.get(
        url,
        auth=HTTPBasicAuth(JIRA_EMAIL, JIRA_API_TOKEN),
        headers={
            "Accept": "application/json"
        }
    )

    return response.json()


def get_my_issues():

    url = f"https://{JIRA_DOMAIN}.atlassian.net/rest/api/3/search/jql"

    params = {
        "jql": "assignee = currentUser() AND statusCategory != Done",
        "maxResults": 20,
        "fields": "summary,status,priority"
    }

    response = requests.get(
        url,
        params=params,
        auth=HTTPBasicAuth(JIRA_EMAIL, JIRA_API_TOKEN),
        headers={
            "Accept": "application/json"
        }
    )

    return response.json()