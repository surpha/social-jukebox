// Build: npx tailwindcss@3 -c tailwind.config.js -i tailwind.input.css -o app/static/app.css --minify
module.exports = {
    content: ['./app/templates/**/*.html', './app/static/**/*.js'],
    theme: {
        extend: {
            colors: {
                'sp-green': '#67f5ae',
                'sp-green-hover': '#a4ffcf',
                'sp-black': '#081310',
                'sp-dark': '#10221d',
                'sp-card': '#19352d',
                'sp-hover': '#24463c',
                'sp-light': '#b5c9c1',
                'sp-white': '#ffffff',
            },
            fontFamily: { sans: ['Inter', 'system-ui', 'sans-serif'] },
        },
    },
};
