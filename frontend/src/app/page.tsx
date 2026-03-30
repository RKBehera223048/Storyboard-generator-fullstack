"use client";

import { useState } from "react";
import HeroSection from "./components/HeroSection";
import StoryInput from "./components/StoryInput";
import GenerateButton from "./components/GenerateButton";
import ProgressScreen from "./components/ProgressScreen";
import StoryboardGallery from "./components/StoryboardGallery";
import { AppState, SceneResult } from "./types";
import { motion, AnimatePresence } from "framer-motion";

interface ProgressData {
  current: number;
  total: number;
  scene_number?: number;
  prompt?: string;
}

export default function Home() {
  const [appState, setAppState] = useState<AppState>("idle");
  const [story, setStory] = useState("");
  const [statusMessage, setStatusMessage] = useState("");
  const [progress, setProgress] = useState<ProgressData | null>(null);
  const [scenes, setScenes] = useState<SceneResult[]>([]);
  const [errorMsg, setErrorMsg] = useState("");

  const handleGenerate = async () => {
    if (!story.trim() || story.length < 10) {
      setErrorMsg("Please enter a longer story (at least 10 characters).");
      return;
    }

    // Reset state
    setAppState("generating");
    setStatusMessage("Connecting to advanced LLM...");
    setProgress(null);
    setScenes([]);
    setErrorMsg("");

    try {
      const response = await fetch("/api/generate-story", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ story }),
      });

      if (!response.ok) {
        throw new Error(`Failed to start generation: ${response.statusText}`);
      }
      
      if (!response.body) throw new Error("No response body");

      const reader = response.body.getReader();
      const decoder = new TextDecoder("utf-8");

      let done = false;

      while (!done) {
        const { value, done: readerDone } = await reader.read();
        done = readerDone;
        if (value) {
          const chunk = decoder.decode(value, { stream: true });
          const lines = chunk.split("\n");
          
          let eventType = "";
          for (const line of lines) {
            if (line.startsWith("event:")) {
              eventType = line.replace("event:", "").trim();
            } else if (line.startsWith("data:")) {
              const dataStr = line.replace("data:", "").trim();
              if (!dataStr) continue;

              try {
                const data = dataStr.startsWith("{") || dataStr.startsWith("[") 
                  ? JSON.parse(dataStr) 
                  : dataStr;

                // Handle Events
                if (eventType === "status") {
                  setStatusMessage(data);
                } else if (eventType === "scenes") {
                  setScenes(data);
                } else if (eventType === "progress") {
                  setProgress(data);
                  setStatusMessage(`Generating Frame ${data.current} of ${data.total}`);
                } else if (eventType === "image") {
                  // Update the specific scene with the generated image URL
                  setScenes((prev) => 
                    prev.map((scene) => 
                      scene.scene_number === data.scene_number 
                        ? { ...scene, image_url: data.image_url } 
                        : scene
                    )
                  );
                } else if (eventType === "complete") {
                  setAppState("complete");
                  setStatusMessage("Storyboard Complete!");
                  done = true; // Complete the streaming
                } else if (eventType === "error") {
                  throw new Error(data);
                }
              } catch (parseError) {
                console.error("Error parsing SSE data line:", dataStr, parseError);
              }
            }
          }
        }
      }
    } catch (error: any) {
      console.error("Generation error:", error);
      setErrorMsg(error.message || "An unexpected error occurred.");
      setAppState("error");
    }
  };

  return (
    <main className="min-h-screen py-16 px-4 md:px-12 lg:px-24 flex flex-col items-center selection:bg-purple-500/30 overflow-x-hidden">
      
      {/* Container to restrict max width for large screens */}
      <div className="w-full max-w-6xl mx-auto flex flex-col items-center">
        
        {/* Header / Hero */}
        <HeroSection />

        {/* Input & Action Area */}
        <AnimatePresence mode="wait">
          {appState === "idle" || appState === "error" ? (
            <motion.div
              key="input-section"
              className="w-full max-w-4xl flex flex-col items-center z-10"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20, scale: 0.95, filter: "blur(10px)" }}
              transition={{ duration: 0.5 }}
            >
              {errorMsg && (
                <div className="mb-6 p-4 glass border-red-500/30 text-red-200 rounded-lg w-full text-center font-medium">
                  {errorMsg}
                </div>
              )}
              
              <StoryInput 
                value={story} 
                onChange={setStory} 
                disabled={false} 
              />
              <GenerateButton 
                onClick={handleGenerate} 
                disabled={story.length < 10} 
                isGenerating={false} 
              />
            </motion.div>
          ) : (
            <motion.div
              key="progress-section"
              className="w-full"
              initial={{ opacity: 0, scale: 0.95 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.8, delay: 0.2 }}
            >
              {appState === "generating" && (
                <ProgressScreen 
                  status={statusMessage} 
                  progress={progress} 
                />
              )}
            </motion.div>
          )}
        </AnimatePresence>

        {/* Render Gallery whenever we have scenes (updates progressively) */}
        {scenes.length > 0 && (
          <StoryboardGallery scenes={scenes} />
        )}
      </div>

    </main>
  );
}
