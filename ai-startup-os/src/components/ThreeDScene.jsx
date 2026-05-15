import React, { useState } from 'react';
import { Loader2 } from 'lucide-react';

export default function ThreeDScene() {
  const [isLoading, setIsLoading] = useState(true);

  return (
    <div className="relative w-full h-[500px] md:h-[700px] overflow-hidden rounded-2xl border border-slate-200 bg-slate-50 shadow-sm">
      {isLoading && (
        <div className="absolute inset-0 flex items-center justify-center bg-slate-50 z-10">
          <div className="flex flex-col items-center gap-2">
            <Loader2 className="w-8 h-8 animate-spin text-indigo-600" />
            <span className="text-sm font-medium text-slate-500">Loading 3D Scene...</span>
          </div>
        </div>
      )}
      
      {/* 
        Using an iframe instead of @splinetool/react-spline because the URL provided 
        is a public viewer link, not a .splinecode React export link.
      */}
      <iframe 
        src="https://my.spline.design/claritystream-i3yuChGlgmSFhdGT44srJuoX/" 
        frameBorder="0" 
        width="100%" 
        height="100%"
        onLoad={() => setIsLoading(false)}
        className="w-full h-full border-0"
        title="Clarity Stream 3D Scene"
      />
    </div>
  );
}
