"use client";

import { motion } from "framer-motion";

interface ProgressScreenProps {
  status: string;
  progress: { current: number; total: number; scene_number?: number; prompt?: string } | null;
}

export default function ProgressScreen({ status, progress }: ProgressScreenProps) {
  // Calculate percentage
  const percentage = progress && progress.total > 0 
    ? Math.round((progress.current / progress.total) * 100) 
    : 0;

  return (
    <div className="w-full max-w-2xl mx-auto py-12">
      <motion.div
        initial={{ opacity: 0, scale: 0.95 }}
        animate={{ opacity: 1, scale: 1 }}
        exit={{ opacity: 0, scale: 0.95 }}
        className="glass rounded-2xl p-8 md:p-12 relative overflow-hidden"
      >
        {/* Animated background pulse */}
        <div className="absolute inset-0 bg-gradient-to-b from-purple-500/10 to-transparent animate-pulse-slow pointer-events-none" />

        <div className="flex flex-col items-center justify-center text-center z-10 relative">
          {/* Orbital animation loader */}
          <div className="relative w-32 h-32 mb-8">
            <div className="absolute inset-0 border-t-2 border-purple-500 rounded-full animate-spin [animation-duration:2s]" />
            <div className="absolute inset-2 border-r-2 border-cyan-400 rounded-full animate-[spin_3s_linear_infinite_reverse]" />
            <div className="absolute inset-4 border-b-2 border-pink-500 rounded-full animate-[spin_1.5s_linear_infinite]" />
            
            <div className="absolute inset-0 flex items-center justify-center">
              <span className="text-2xl font-bold font-heading text-transparent bg-clip-text bg-gradient-to-br from-white to-gray-400">
                {progress ? `${percentage}%` : "..."}
              </span>
            </div>
          </div>

          {/* Status Text */}
          <h3 className="text-xl font-medium text-gray-200 mb-2">
            {status}
          </h3>
          
          {progress && progress.prompt && (
            <p className="text-sm text-gray-400 max-w-md mx-auto line-clamp-2 mt-2 italic">
              " {progress.prompt} "
            </p>
          )}

          {/* Progress Bar Container */}
          {progress && progress.total > 0 && (
            <div className="w-full h-2 bg-gray-800 rounded-full mt-8 overflow-hidden">
              <motion.div 
                className="h-full bg-gradient-to-r from-purple-500 via-cyan-500 to-pink-500 rounded-full"
                initial={{ width: 0 }}
                animate={{ width: `${percentage}%` }}
                transition={{ duration: 0.5, ease: "easeInOut" }}
              />
            </div>
          )}
        </div>
      </motion.div>
    </div>
  );
}
