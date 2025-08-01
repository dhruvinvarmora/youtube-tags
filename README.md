# YouTube SEO Content Generator

This project is a Django-based web application that generates optimized YouTube video titles, descriptions, and hashtags using AI (Gemini API) and real-time trend data. It helps creators boost their video discoverability and engagement.

## Features

- Generate SEO-optimized YouTube titles, descriptions, and hashtags
- Uses Google Gemini AI for content generation
- Fetches real YouTube and Google Trends data
- Modern UI with Tailwind CSS and Font Awesome
- Copy-to-clipboard functionality for generated content

## Project Structure

```
youtube_tags/
│   .env
│   db.sqlite3
│   manage.py
│
├── youtube_tags/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── youtube_generator/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── generator.py
│   ├── models.py
│   ├── tests.py
│   ├── views.py
│   └── migrations/
│
├── users/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── views.py
│   └── migrations/
│
└── templates/
    └── youtube_generator/
        └── index.html
```

## Setup Instructions

1. **Clone the repository**

   ```sh
   git clone <your-repo-url>
   cd youtube_tags
   ```

2. **Install dependencies**

   ```sh
   pip install -r requirements.txt
   ```

3. **Configure environment variables**

   Create a `.env` file in the root directory with your API keys:

   ```
   GEMINI_API_KEY=your_gemini_api_key
   YOUTUBE_API_KEY=your_youtube_api_key
   ```

4. **Apply migrations**

   ```sh
   python manage.py migrate
   ```

5. **Run the development server**

   ```sh
   python manage.py runserver
   ```

6. **Access the app**

   Open [http://localhost:8000](http://localhost:8000) in your browser.

## Main Files

- [youtube_generator/views.py](youtube_generator/views.py): Handles main page logic ([`HomeView`](youtube_generator/views.py))
- [youtube_generator/generator.py](youtube_generator/generator.py): Implements AI-powered content generation ([`YouTubeContentGenerator`](youtube_generator/generator.py))
- [templates/youtube_generator/index.html](templates/youtube_generator/index.html): Frontend template

## License

MIT License
