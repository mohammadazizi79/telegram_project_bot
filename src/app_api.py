import requests


# ----------------- MOVIE API ---------------------------
def get_movie_info_by_id(movie_id):
    url = f'https://moviesapi.ir/api/v1/movies/{movie_id}'
    response = requests.get(url)
    if response.status_code != 200:
        return 'ERROR'
    else:
        response = response.json()
        title = response['title']
        country = response['country']
        director = response['director']
        year = response['year']
        imdb_rate = response['imdb_rating']

        return (title, country, director, year, imdb_rate)


def get_movie_info_by_name(movie_name):
    url = f'https://moviesapi.ir/api/v1/movies'
    params_dict = {
        'q': movie_name
    }
    response = requests.get(url, params=params_dict)
    if response.status_code != 200:
        return 'ERROR'
    else:
        response = response.json()
        result = response['data'][0]
        title = result['title']
        year = result['year']
        country = result['country']
        imdb_rate = result['imdb_rating']
        return (title, country, year, imdb_rate)

# ------------------- MUSIC API -----------------------
def get_music_info_by_name(music_name):
    url = "https://itunes.apple.com/search"

    params_dict = {
        'term': music_name,
        'media': 'music',
        'entity': 'song',
        'limit': 1
    }

    response = requests.get(url, params=params_dict)

    if response.status_code != 200:
        return "ERROR"

    else:
        response = response.json()
        result = response["results"][0]

        track_name = result["trackName"]
        album_name = result["collectionName"]
        artist_name = result["artistName"]
        genre = result["primaryGenreName"]
        preview_url = result['previewUrl']

        return (track_name, album_name, artist_name, genre, preview_url)


# if __name__ == '__main__':
#     # id =  input('Enter Your movie id: ')
#     # result = get_movie_info_by_id(id)
#     # print(f'result is: {result}')
#     movie_name = input('enter movie name: ')
#     result = get_movie_info_by_name(movie_name)
#     print(f'result: {result}')

if __name__ == '__main__':
    music_name = input('enter music name: ')
    result = get_music_info_by_name(music_name)
    print(result)