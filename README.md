![Movie Recommendation System](image.png)

# 🎬 Movie Recommendation System

![Movie Recommendation System](image.png)

## Overview

An intelligent movie recommendation system built with Python and Streamlit that suggests movies based on cosine similarity analysis. Users can enter their favorite movie, and the system will recommend the top 19 most similar movies using advanced machine learning techniques.

## How It Works

The system uses **cosine similarity** to measure the similarity between movies based on their attributes. Cosine similarity is a metric used to measure the similarity between two vectors by calculating the cosine of the angle between them.

### Features

- 🎯 **Smart Search**: Uses `difflib` to find close matches for partial or slightly misspelled movie titles
- 📊 **Cosine Similarity**: Advanced similarity calculation to find related movies
- 🔍 **Top 19 Recommendations**: Displays the most similar movies ranked by similarity score
- 💻 **User-Friendly Interface**: Simple and intuitive Streamlit web interface

## Project Structure

```
Movie Recommendation System/
├── main.py                 # Main Streamlit application
├── similarity_model.sav    # Pre-trained cosine similarity model (pickle file)
├── movies_df.sav           # Movies dataset (pickle file)
├── image.png               # Project image/banner
└── README.md              # This file
```

## Requirements

- Python 3.7+
- streamlit
- pandas
- scikit-learn
- pickle (built-in)
- difflib (built-in)

## Installation

1. **Clone or download the project** into your desired directory
2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. **Install required packages**:
   ```bash
   pip install streamlit pandas scikit-learn
   ```

## Usage

1. **Navigate to the project directory**:
   ```bash
   cd "Movie Recommendation System"
   ```

2. **Activate the virtual environment** (if you created one):
   ```bash
   venv\Scripts\activate  # Windows
   ```

3. **Run the Streamlit application**:
   ```bash
   streamlit run main.py
   ```

4. **Open your browser** (usually automatically redirected to `http://localhost:8501`)

5. **Enter your favorite movie** in the text input field

6. **Click "Recommend Movies"** to see the top 19 similar movies

## How to Use the System

1. Launch the application using the command above
2. Type in the name of a movie you like (exact spelling not required)
3. Click the "Recommend Movies" button
4. View the list of 19 recommended movies ranked by similarity

**Example**:
- Input: "Inception"
- Output: List of 19 movies similar to Inception based on cosine similarity scores

## Technical Details

### Cosine Similarity

The system uses cosine similarity to compare movies by treating each movie's attributes as a vector. The formula calculates:

$$\text{cosine similarity} = \frac{A \cdot B}{||A|| \cdot ||B||}$$

Where:
- A and B are feature vectors for two movies
- The result is a value between -1 and 1 (typically 0 to 1 for movie features)
- Higher values indicate greater similarity

### Pre-trained Models

- **similarity_model.sav**: Contains pre-calculated cosine similarity scores between all movies in the dataset
- **movies_df.sav**: Pandas DataFrame containing the movie dataset with relevant features

## Files Description

| File | Description |
|------|-------------|
| `main.py` | Streamlit application that handles user interaction and displays recommendations |
| `similarity_model.sav` | Pre-computed cosine similarity matrix in pickle format |
| `movies_df.sav` | Dataset of movies with titles and features in pickle format |
| `image.png` | Banner/logo image for the project |

## Example Output

```
Enter your favourite movie: The Shawshank Redemption
[Click "Recommend Movies"]

Recommended Movies:
1. The Godfather
2. The Dark Knight
3. Pulp Fiction
4. The Lord of the Rings
... (and 16 more)
```

## Troubleshooting

### Movie not found
- Ensure the movie name is spelled correctly or close to the actual title
- The system uses fuzzy matching, but very different spellings may not be found
- Try searching with just the first part of the title

### Streamlit not running
- Make sure all requirements are installed: `pip install -r requirements.txt`
- Ensure you're in the correct directory: `cd "Movie Recommendation System"`
- Try: `streamlit run main.py --logger.level=debug`

### Port already in use
- Streamlit runs on port 8501 by default
- Use: `streamlit run main.py --server.port=8502` for a different port

## Future Enhancements

- Add filtering by genre, release year, or rating
- Display movie details (plot, cast, IMDb score)
- User rating history and personalized recommendations
- Collaborative filtering approach
- Integration with IMDb or TMDB API

## License

This project is free to use and modify for educational and personal purposes.

## Author

Movie Recommendation System - March 2026

---

**Enjoy discovering your next favorite movie! 🍿**
