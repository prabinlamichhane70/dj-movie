# from django.shortcuts import render
# from app_watchlist.models import Movie
# from django.http import JsonResponse



# # Create your views here.
# def movie_list(request):
#     movies = Movie.objects.all()
#     # return JsonResponse
#     data = {'movies': list(movies.values())}
#     return JsonResponse(data)

#     # print(list(movies.values()))

# #create individual movie details

# def movie_details(request, pk):
#     movie = Movie.objects.get(pk = pk)
#     data = {
#         'name': movie.name,
#         'description': movie.description,
#         'active': movie.active
#     }
#     # print(movie.name)
#     # print(data)
#     return JsonResponse(data)
