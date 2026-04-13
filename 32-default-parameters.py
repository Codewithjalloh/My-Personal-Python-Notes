# Import date class for weekday name
from datetime import date


def get_weekday():
    # Today’s weekday name as string
    return date.today().strftime('%A')


def create_new_post(post, weekday=get_weekday()):
    # Copy dict and add created_on_weekday key
    post_copy = post.copy()
    post_copy['created_on_weekday'] = weekday
    return post_copy


initial_post = {
    'id': 243,
    'author': 'William',
}

post_with_weekday = create_new_post(initial_post)

print(post_with_weekday)
