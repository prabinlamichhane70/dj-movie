from django.shortcuts import render, HttpResponse
from rest_framework.decorators import api_view
from app_watchlist.models import Movie
from rest_framework.response import Response
from app_watchlist.api.serializers import MovieSerializer

@api_view(['GET'])
def movie_list(request):
    movies = Movie.objects.all()
    serializer = MovieSerializer(movies, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def movie_details(request, pk):
    movies = Movie.objects.get(pk = pk)
    serializer = MovieSerializer(movies)
    return Response(serializer.data)