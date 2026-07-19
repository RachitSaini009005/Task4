# mention = CommentMention(
#                 comment_id=comment_id,
#                 user_id=user.id
#             )
from pydantic import BaseModel
def CommentMention(BaseModel):
    comment_id : int
    user_id : int

    