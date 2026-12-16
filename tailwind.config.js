// Build: npx tailwindcss@3 -c tailwind.config.js -i tailwind.input.css -o app/static/app.css --minify
module.exports = {
    content: ['./app/templates/**/*.html', './app/static/**/*.js'],
    theme: {
        extend: {
            colors: {
                'sp-green': '#57e596',
                'sp-green-hover': '#76efa9',
                'sp-black': '#101010',
                'sp-dark': '#181818',
                'sp-card': '#262626',
                'sp-hover': '#353535',
                'sp-light': '#b6b6b6',
                'sp-white': '#ffffff',
            },
            fontFamily: { sans: ['DM Sans', 'system-ui', 'sans-serif'] },
        },
    },
};
