"use client";

import { motion } from "framer-motion";

export default function HeroSection() {
  return (
    <div className="text-center max-w-3xl mx-auto mb-12 relative z-10">
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8, ease: "easeOut" }}
      >
        <h1 className="text-5xl md:text-7xl font-bold mb-6 tracking-tight text-transparent bg-clip-text bg-gradient-to-r from-purple-400 via-cyan-400 to-pink-500 pb-2">
          Storyboard & Scene Generator
        </h1>
      </motion.div>
      <motion.p
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 1, delay: 0.3 }}
        className="text-lg md:text-xl text-gray-400 font-light"
      >
        Transform your narrative text into a stunning visual storyboard using a local LLM and advanced image generation.
      </motion.p>
    </div>
  );
}
