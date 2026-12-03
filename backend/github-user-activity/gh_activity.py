import urllib.request as request
import json
import os
from enum import Enum

DATA_DIR = "/backend/github-user-activity/data"

class Types(Enum):
    PUSH = "PushEvent"
    CREATE = "CreateEvent"
    DELETE = "DeleteEvent"
    WATCH = "WatchEvent"
    FORK = "ForkEvent"
    FORK_APPLY = "ForkApplyEvent"
    MEMBER = "MemberEvent"
    PUBLIC = "PublicEvent"
    GIST = "GistEvent"
    ISSUES = "IssuesEvent"
    ISSUE_COMMENT = "IssueCommentEvent"
    PULL_REQUEST = "PullRequestEvent"
    PULL_REQUEST_REVIEW = "PullRequestReviewEvent"
    PULL_REQUEST_REVIEW_COMMENT = "PullRequestReviewCommentEvent"
    COMMIT_COMMENT = "CommitCommentEvent"
    GOLLUM = "GollumEvent"
    DOWNLOAD = "DownloadEvent"
    FOLLOW = "FollowEvent"
    PAGE_BUILD = "PageBuildEvent"
    STATUS = "StatusEvent"
    DEPLOYMENT = "DeploymentEvent"
    DEPLOYMENT_STATUS = "DeploymentStatusEvent"
    REPOSITORY = "RepositoryEvent"
    RELEASE = "ReleaseEvent"
    TEAM_ADD = "TeamAddEvent"
    DISCUSSION = "DiscussionEvent"
    SPONSORSHIP = "SponsorshipEvent"

class QueryFileError(Exception):
    """Raised when the JSON file exists but can't be used."""

class GHActivity:
    def __init__(self, username):
        self.user_activities = []
        self.username = username

    def query_user(self):
        QUERY = f"https://api.github.com/users/{self.username}/events"
        self.user_activities = json.loads(request.urlopen(QUERY).read())
        self.save()
        return self.user_activities

    def save(self):
        os.makedirs(DATA_DIR, exist_ok=True)
        FILE = os.path.join(DATA_DIR, f"{self.username}_activity.json")
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(self.user_activities, f, indent=4, ensure_ascii=False)

    def treat_data(self):
        counts = {}
        frases = []
        for e in self.user_activities:
            event = e["type"]
            repo = e["repo"]["name"]
            counts.setdefault(event, {})
            counts[event][repo] = counts[event].get(repo, 0) + 1

        for event_type, repos in counts.items():
            if event_type == Types.PUSH.value:
                for repo, count in repos.items():
                    frases.append(f'{self.username} fez push {count} vezes no repo {repo}')
            elif event_type == Types.CREATE.value:
                for repo, count in repos.items():
                    frases.append(f'{self.username} criou {count} repositório(s)')
            else:
                for repo, count in repos.items():
                    frases.append(f'Repo {repo}, Quantidade: {count}')
        
        return frases

# teste = GHActivity("enzslv4")

# teste.query_user()
# dados = teste.treat_data()

# print(dados)