"use client";

import { motion } from "framer-motion";

interface GenerateButtonProps {
  onClick: () => void;
  disabled: boolean;
  isGenerating: boolean;
}

export default function GenerateButton({ onClick, disabled, isGenerating }: GenerateButtonProps) {
  return (
    <motion.button
      whileHover={{ scale: disabled ? 1 : 1.02 }}
      whileTap={{ scale: disabled ? 1 : 0.98 }}
      onClick={onClick}
      disabled={disabled}
      className={`
        relative px-8 py-4 w-full md:w-auto mt-8 font-bold text-lg rounded-full overflow-hidden
        transition-all duration-300 min-w-[240px] shadow-[0_0_40px_rgba(139,92,246,0.3)]
        ${disabled ? 'opacity-50 cursor-not-allowed' : 'hover:shadow-[0_0_60px_rgba(139,92,246,0.5)] cursor-pointer'}
      `}
    >
      <div className={`absolute inset-0 bg-gradient-to-r from-purple-600 to-cyan-600 ${isGenerating && 'animate-pulse-slow'}`}></div>
      
      {/* Shimmer effect */}
      <div className="absolute inset-0 -translate-x-full hover:animate-[shimmer_1.5s_infinite] bg-gradient-to-r from-transparent via-white/20 to-transparent skew-x-12"></div>
      
      <span className="relative flex items-center justify-center gap-3 text-white">
        {isGenerating ? (
          <>
            <svg className="animate-spin h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
              <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
              <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
            </svg>
            Generating...
          </>
        ) : (
          "Generate Storyboard"
        )}
      </span>
    </motion.button>
  );
}
