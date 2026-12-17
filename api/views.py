from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Task, Category
from .serializers import TasksSerializer, CategorySerializer

# =================================
# TASKS
# =================================
@api_view(['GET'])
def get_tasks(request):
    if request.method == 'GET':
        tasks = Task.objects.all()
        serializer = TasksSerializer(tasks, many=True)
        return Response(serializer.data)    
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_task_by_id(request):
    if request.method == 'GET':
        try:
            task = Task.objects.all()
        except:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = TasksSerializer(task)
        return Response(serializer.data)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_task(request):
    if request.method == 'POST':
        new_task = request.data
        serializer = TasksSerializer(data=new_task)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def update_task(request):
    if request.method == 'PUT':
        id = request.data['id']
        try:
            updated_task = Task.objects.get(pk=id)
        except:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = TasksSerializer(updated_task, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_task(request, id):
    if request.method == 'DELETE':
        try:
            task_to_delete = Task.objects.get(pk=id)
            task_to_delete.delete()
            return Response(status=status.HTTP_202_ACCEPTED)
        except: 
            return Response(status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_400_BAD_REQUEST)

# =================================
# CATEGORY
# =================================
@api_view(['GET'])
def get_categories(request):
    if request.method == 'GET':
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_category_by_id(request):
    if request.method == 'GET':
        try:
            category = Category.objects.all()
        except:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = CategorySerializer(category)
        return response(serializer.data)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_category(request):
    if request.method == 'POST':
        new_category = request.data
        serializer = CategorySerializer(data=new_category)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def update_category(request):
    if request.method == 'PUT':
        id = request.data['id']
        try:
            updated_category = Category.objects.get(pk=id)
        except:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = CategorySerializer(updated_category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_category(request, id):
    if request.method == 'DELETE':
        try:
            category_to_delete = Category.objects.get(pk=id)
            category_to_delete.delete()
            return Response(status=status.HTTP_202_ACCEPTED)
        except:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_400_BAD_REQUEST)