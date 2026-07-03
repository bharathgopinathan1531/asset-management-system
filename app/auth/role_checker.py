from fastapi import HTTPException, status


def role_required(role: str):
    def checker(current_user):
        if current_user.role != role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission Denied"
            )
        return current_user

    return checker