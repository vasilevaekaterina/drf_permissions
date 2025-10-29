from rest_framework import permissions


class IsOwnerOrReadOnly(permissions.BasePermission):
    '''Разрешение на изменение/удаление только для владельца'''
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.creator == request.user


class IsOwnerOrAdmin(permissions.BasePermission):
    '''Разрешение для владельца или администратора'''
    def has_object_permission(self, request, view, obj):
        if request.user and request.user.is_staff:
            return True
        return obj.creator == request.user
