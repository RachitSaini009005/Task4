from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


def currentuser(token: str = Depends(oauth2_scheme)):
    # Validate JWT token
    # Get user from database
    # Return logged-in user
    pass

def team_lead_required(
    current_user = Depends(get_current_user)
):

    if current_user.role != "TEAM_LEAD":
        raise HTTPException(
            status_code=403,
            detail="Only Team Leads can access reports"
        )

    return current_user