const isProduction = process.env.NODE_ENV === "production";

// In local development, proxy backend calls through the Next.js dev server
// so the browser sees same-origin requests and cookies are handled reliably.
const getBaseUrl = () => {
    if (process.env.NEXT_PUBLIC_API_URL) return process.env.NEXT_PUBLIC_API_URL;

    if (!isProduction) {
        return "/api";
    }

    return "https://docuflux-backend.onrender.com";
};

export const API_URL = getBaseUrl();
console.log("Detected API_URL in config.ts:", API_URL);
