from api import create_app
from api.newsfeed import Newsfeed
from os import environ

valid_tokens = [environ["NEWSFEED_SERVICE_TOKEN"]]
feed_urls = [
    "https://www.martinfowler.com/feed.atom",
    "https://www.reddit.com/r/sysadmin/.rss",
]

app = create_app(valid_tokens, Newsfeed(feed_urls))
