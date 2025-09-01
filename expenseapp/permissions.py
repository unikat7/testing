# permissions.py

from rest_framework.permissions import BasePermission,SAFE_METHODS



class AdminOnlyWrite(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        if request.method=="POST" or request.method=="PUT" or request.method=="DELETE":
            if request.user.is_superuser:
                return True
            return False
        
class UsernamePermission(BasePermission):
    def has_permission(self, request, view):
        pass
            
        
