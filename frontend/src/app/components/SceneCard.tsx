"use client";

import { motion } from "framer-motion";
import { SceneResult } from "../types";
import Image from "next/image";

interface SceneCardProps {
  scene: SceneResult;
  index: number;
  onClick: (scene: SceneResult) => void;
}

export default function SceneCard({ scene, index, onClick }: SceneCardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5, delay: index * 0.1 }}
      className="group relative rounded-xl overflow-hidden cursor-pointer hover:shadow-[0_0_30px_rgba(139,92,246,0.2)] transition-shadow duration-300"
      onClick={() => onClick(scene)}
    >
      {/* Aspect ratio container (typical 16:9 for storyboard) */}
      <div className="relative aspect-video w-full bg-[#12121a]">
        {scene.image_url ? (
          <Image
            src={scene.image_url}
            alt={`Scene ${scene.scene_number}`}
            fill
            sizes="(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 33vw"
            className="object-cover group-hover:scale-105 transition-transform duration-700 ease-[cubic-bezier(0.25,0.46,0.45,0.94)]"
            unoptimized // Using unoptimized as images come from external fastapi backend in dev
          />
        ) : (
          <div className="absolute inset-0 flex items-center justify-center">
            <div className="w-8 h-8 border-t-2 border-purple-500 rounded-full animate-spin" />
          </div>
        )}

        {/* Hover Overlay */}
        <div className="absolute inset-0 bg-gradient-to-t from-black/90 via-black/40 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300 p-6 flex flex-col justify-end">
          <h4 className="text-cyan-400 font-bold font-heading text-lg mb-2">
            Scene {scene.scene_number}
          </h4>
          <p className="text-gray-200 text-sm line-clamp-3">
            {scene.visual_prompt}
          </p>
        </div>
        
        {/* Scene Index Badge (always visible) */}
        <div className="absolute top-4 left-4 bg-black/60 backdrop-blur-md border border-white/10 text-white text-xs font-bold px-3 py-1.5 rounded-full group-hover:opacity-0 transition-opacity duration-300">
          {scene.scene_number}
        </div>
      </div>
    </motion.div>
  );
}
