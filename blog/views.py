from rest_framework.views import APIView
from rest_framework.response import Response
from . models import Post
from . serializers import PostSerializer
from rest_framework import status
from django.db.models import Q

# Create your views here.

class BlogView(APIView) :

    def post(self, request):
        data = request.data
        serializer = PostSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    def get(self, request, id=None):

        if id is None:

            term = request.query_params.get('term')

            if term:
                posts = Post.objects.filter(
                    Q(title__icontains=term) |
                    Q(content__icontains=term) |
                    Q(category__icontains=term)
                )
                return Response(PostSerializer(posts, many=True).data, status=status.HTTP_200_OK)
            else:
                posts = Post.objects.all()
                serializer = PostSerializer(posts, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)

        else:
            try:
                post = Post.objects.get(id=id)
                serializer = PostSerializer(post)
                return Response(serializer.data, status=status.HTTP_200_OK)

            except Post.DoesNotExist:
                return Response(
                    {"error": "Post not found"},
                    status=status.HTTP_404_NOT_FOUND
                )
            
                
    def put(self, request, id):

        try:
            post = Post.objects.get(id=id)
            serializer = PostSerializer(post,data=request.data, partial = True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            else:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Post.DoesNotExist:
            return Response({"error": "Post not found"}, status=status.HTTP_404_NOT_FOUND)
        
    def delete(self, request, id):

        try:
            post = Post.objects.get(id=id)
            post.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Post.DoesNotExist:
            return Response({"error": "Post not found"}, status=status.HTTP_404_NOT_FOUND)