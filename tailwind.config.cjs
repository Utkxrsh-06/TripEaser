module.exports = {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        trip: { ink: '#263632', sage: '#4d8175', mist: '#e6f0eb', paper: '#f7f8f5' },
      },
      fontFamily: { sans: ['Inter', 'Segoe UI', 'sans-serif'] },
      borderRadius: { card: '12px' },
    },
  },
  plugins: [],
};
