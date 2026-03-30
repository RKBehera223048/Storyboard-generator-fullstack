"use client";

import React, { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { SceneResult } from "../types";
import SceneCard from "./SceneCard";
import Image from "next/image";

interface StoryboardGalleryProps {
  scenes: SceneResult[];
}

export default function StoryboardGallery({ scenes }: StoryboardGalleryProps) {
  const [selectedScene, setSelectedScene] = React.useState<SceneResult | null>(null);

  // Filter out scenes that don't have images yet
  const completedScenes = scenes.filter((s) => s.image_url);

  if (completedScenes.length === 0) return null;

  return (
    <div className="w-full mt-16 mb-24">
      <div className="flex items-center justify-between mb-8">
        <h2 className="text-3xl font-bold font-heading text-white">Your Storyboard</h2>
        <span className="text-gray-400 text-sm font-mono glass px-3 py-1 rounded-full">
          {completedScenes.length} {completedScenes.length === 1 ? 'Frame' : 'Frames'}
        </span>
      </div>

      {/* Masonry-like Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {completedScenes.map((scene, index) => (
          <SceneCard 
            key={scene.scene_number} 
            scene={scene} 
            index={index} 
            onClick={setSelectedScene} 
          />
        ))}
      </div>

      {/* Lightbox / Fullscreen Modal */}
      <AnimatePresence>
        {selectedScene && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-50 flex items-center justify-center p-4 md:p-12 bg-black/90 backdrop-blur-sm"
            onClick={() => setSelectedScene(null)}
          >
            <motion.div
              initial={{ scale: 0.95, y: 20 }}
              animate={{ scale: 1, y: 0 }}
              exit={{ scale: 0.95, y: 20 }}
              transition={{ type: "spring", damping: 25, stiffness: 300 }}
              className="relative w-full max-w-6xl max-h-full flex flex-col md:flex-row bg-[#12121a] rounded-2xl overflow-hidden border border-white/10"
              onClick={(e) => e.stopPropagation()}
            >
              {/* Close Button */}
              <button 
                className="absolute top-4 right-4 z-10 w-10 h-10 bg-black/50 hover:bg-black/80 rounded-full flex items-center justify-center text-white transition-colors border border-white/20"
                onClick={() => setSelectedScene(null)}
              >
                ✕
              </button>

              {/* Image Side */}
              <div className="relative flex-1 md:w-2/3 max-h-[60vh] md:max-h-full bg-black min-h-[300px]">
                {selectedScene.image_url && (
                  <Image
                    src={selectedScene.image_url}
                    alt={`Scene ${selectedScene.scene_number}`}
                    fill
                    className="object-contain"
                    unoptimized
                  />
                )}
              </div>

              {/* Text Side */}
              <div className="flex-1 md:w-1/3 p-6 md:p-10 flex flex-col justify-center overflow-y-auto max-h-[40vh] md:max-h-full no-scrollbar">
                <div className="text-cyan-400 font-mono text-sm mb-4">
                  SCENE {String(selectedScene.scene_number).padStart(2, '0')}
                </div>
                <h3 className="text-2xl font-bold text-white mb-6 font-heading">
                  Visual Prompt
                </h3>
                <p className="text-gray-300 text-lg leading-relaxed font-light">
                  {selectedScene.visual_prompt}
                </p>
              </div>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
