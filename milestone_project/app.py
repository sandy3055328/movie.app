
MENU_PROMPT = "\nEnter 'a' to add a movie, 'l' to see your movies, 'f' to find a movie by title, or 'q' to quit: "
movies = []


def add_movies():
    title = input("Enter the movie title: ")
    director = input("Enter the movie director: ")
    year = input("Enter the movie release year: ")
    
    movies.append({
        'title': title,
        'director': director,
        'year': year
        
    })

def show_movies():
    
    for movie in movies:
        
        print_movie(movie)
        

def print_movie(movie):
    
    print(f'title : {movie["title"]}')
    print(f'director : {movie["director"]}')
    print(f'year : {movie["year"]}')
    
    

def find_movie():
    
    search = input("enter the what movie your looking : ")
    
    for movie in movies:
        
        if movie['title'] == search:
            
            print_movie(movie)
        
        

user_options = {
    
    'a' : add_movies, 
    
    'l' : show_movies,
    
    'f' : find_movie
    
    
}

def menu():
    selection = input(MENU_PROMPT)
    while selection != 'q':
        
        if selection in user_options:
            
            selection_function = user_options[selection]
            selection_function()
        else:
            print('Unknown command. Please try again.')
        
        selection = input(MENU_PROMPT)
    
menu()

'''def menu():
    selection = input(MENU_PROMPT)
    while selection != 'q':
        if selection == "a":
            add_movies()
        elif selection == "l":
            show_movies()
        elif selection == "f":
            find_movie()
        else:
            print('Unknown command. Please try again.')
        selection = input(MENU_PROMPT)
    
menu()'''



