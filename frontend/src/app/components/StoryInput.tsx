"use client";

interface StoryInputProps {
  value: string;
  onChange: (value: string) => void;
  disabled: boolean;
}

export default function StoryInput({ value, onChange, disabled }: StoryInputProps) {
  return (
    <div className="w-full relative group">
      <div className="absolute -inset-0.5 bg-gradient-to-r from-purple-500 to-cyan-500 rounded-xl blur opacity-30 group-hover:opacity-60 transition duration-1000 group-hover:duration-200"></div>
      <div className="relative glass rounded-xl overflow-hidden p-[2px]">
        <textarea
          value={value}
          onChange={(e) => onChange(e.target.value)}
          disabled={disabled}
          placeholder="Once upon a time in a cyberpunk metropolis..."
          className="w-full h-48 md:h-64 bg-[#0a0a0f]/80 text-gray-200 placeholder-gray-500 p-6 rounded-lg resize-none outline-none text-lg leading-relaxed focus:bg-[#12121a] transition-colors"
        />
        <div className="absolute bottom-4 right-6 text-xs text-gray-500 font-mono">
          {value.length} / 50000
        </div>
      </div>
    </div>
  );
}
