import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  output: "standalone",
  // To allow serving the images from the backend (locally or in Docker)
  images: {
    remotePatterns: [
      {
        protocol: "http",
        hostname: "localhost",
        port: "8000",
      },
      {
        protocol: "http",
        hostname: "backend",
        port: "8000",
      },
      {
        protocol: "http",
        hostname: "127.0.0.1",
        port: "8000",
      }
    ],
  },
  async rewrites() {
    return [
      {
        source: "/api/:path*",
        destination: process.env.NEXT_PUBLIC_API_URL
          ? `${process.env.NEXT_PUBLIC_API_URL}/api/:path*`
          : "http://localhost:8000/api/:path*", 
      },
      {
        source: "/storyboards/:path*",
        destination: process.env.NEXT_PUBLIC_API_URL
          ? `${process.env.NEXT_PUBLIC_API_URL}/storyboards/:path*`
          : "http://localhost:8000/storyboards/:path*", 
      },
    ];
  },
};

export default nextConfig;
