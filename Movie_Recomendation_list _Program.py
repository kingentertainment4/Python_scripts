"""
Name:Isaackabunga
Date:02/25/2025
Version:1.0
Problem:This is movie recommended list program for a user to process a choice and
navigate through the menu
"""
# define function modules display_menu,add_movie and view_movies
def display_menu():
    """The display menu with options 1.2.3"""
    print("\nMovie Recommendations Menu")
    print("1. Add a Movie")
    print("2. View Recommended Movies")
    print("3. Exit")

#The add movie module allows the user to add a movie to list if not in recommended
def add_movie(movie_list):
    movie = input("Enter the movie title to add: ").strip().title()
    if movie in movie_list:
        print(f"'{movie}' is already in the recommended list.")
    else:
        movie_list.append(movie)
        print(f"'{movie}' has been added to the recommended list.")

def view_movies(movie_list):
    if not movie_list:
        print("No movies in the recommended list.")
    else:
        print("Recommended Movies:")
        for movie in movie_list:
            print(f"- {movie}")

def main():
    """The movie list is empty for user to add recommended movies or select choices"""
    movie_list = []
    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == '1':
            add_movie(movie_list)
        elif choice == '2':
            view_movies(movie_list)
        elif choice == '3':
            print("Exiting the program. Goodbye!")
            break
        else:
            #else statement to handle input validation error
            print("Invalid choice. Please enter a valid option (1-3).")

if __name__ == "__main__":
    main()



