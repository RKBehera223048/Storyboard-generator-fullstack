export interface SceneResult {
  scene_number: number;
  visual_prompt: string;
  image_url?: string;
}

export type AppState = "idle" | "generating" | "complete" | "error";
