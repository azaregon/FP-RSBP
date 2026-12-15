import { useState } from 'react';
import {
  BarChart2,
  BookOpen,
  CalendarRange,
  Compass,
  GitBranch,
  Menu,
  X,
} from 'lucide-react';
import type { HealthResponse, StudentPreset } from '../types/api';

export type ActiveTab = 'builder' | 'plan' | 'readiness' | 'whatif' | 'topics';

interface HeaderProps {
  activeTab: ActiveTab;
  onSelectTab: (tab: ActiveTab) => void;
  health: HealthResponse | null;
  hasPlan: boolean;
  presets: StudentPreset[];
  activePresetId: string | null;
  onSelectPreset: (preset: StudentPreset) => void;
  takenCount: number;
  failedCount: number;
}

const NAV_ITEMS: { id: ActiveTab; label: string; icon: typeof BookOpen }[] = [
  { id: 'builder', label: 'Transcript', icon: BookOpen },
  { id: 'plan', label: 'Study plan', icon: CalendarRange },
  { id: 'readiness', label: 'Readiness', icon: BarChart2 },
  { id: 'whatif', label: 'What-if', icon: GitBranch },
  { id: 'topics', label: 'Topics', icon: Compass },
];

function DependencyMark() {
  return (
    <svg
      width="20"
      height="20"
      viewBox="0 0 20 20"
      fill="none"
      aria-hidden="true"
      className="shrink-0 text-[#171717]"
    >
      <circle cx="4.5" cy="5.5" r="2.25" stroke="currentColor" strokeWidth="1.5" />
      <circle cx="15.5" cy="5.5" r="2.25" fill="currentColor" />
      <circle cx="15.5" cy="14.5" r="2.25" stroke="currentColor" strokeWidth="1.5" />
      <path
        d="M6.75 5.5H13.25M6.2 7.1L13.8 12.9"
        stroke="currentColor"
        strokeWidth="1.5"
        strokeLinecap="round"
      />
    </svg>
  );
}

export function Header({
  activeTab,
  onSelectTab,
  health,
  hasPlan,
  presets,
  activePresetId,
  onSelectPreset,
  takenCount,
  failedCount,
}: HeaderProps) {
  const [mobileOpen, setMobileOpen] = useState(false);

  const sidebarContent = (
    <div className="flex h-full flex-col justify-between px-4 py-5">
      <div>
        {/* Flat Wordmark + Simple Product Glyph */}
        <div className="flex items-center gap-2.5 px-2">
          <DependencyMark />
          <div className="min-w-0">
            <div className="text-[15px] font-semibold leading-none text-[#171717]">
              Study Path
            </div>
            <div className="mt-1 text-xs leading-none text-[#737373]">
              ITS Informatics
            </div>
          </div>
        </div>

        {/* Navigation Section */}
        <div className="mt-6">
          <div className="mb-2 px-2 text-xs font-normal text-[#737373]">
            Workspace
          </div>
          <nav className="space-y-1" aria-label="Main navigation">
            {NAV_ITEMS.map((item) => {
              const Icon = item.icon;
              const active = activeTab === item.id;
              return (
                <button
                  key={item.id}
                  type="button"
                  onClick={() => {
                    onSelectTab(item.id);
                    setMobileOpen(false);
                  }}
                  className={`flex h-9 w-full items-center justify-between rounded-lg px-2 text-sm transition-colors duration-150 ${
                    active
                      ? 'bg-[#ffffff] font-medium text-[#171717] shadow-[0_1px_2px_rgba(0,0,0,0.05)] ring-1 ring-[#171717]/[0.08]'
                      : 'font-normal text-[#525252] hover:bg-[#171717]/[0.04] hover:text-[#171717]'
                  }`}
                >
                  <span className="flex items-center gap-2.5">
                    <span className="flex h-4 w-4 items-center justify-center">
                      <Icon
                        size={16}
                        strokeWidth={1.5}
                        className={active ? 'text-[#171717]' : 'text-[#737373]'}
                      />
                    </span>
                    <span>{item.label}</span>
                  </span>
                  {item.id === 'builder' && takenCount > 0 && (
                    <span className="font-mono text-xs tabular text-[#737373]">
                      {takenCount}
                    </span>
                  )}
                  {item.id === 'plan' && hasPlan && (
                    <span
                      className="h-1.5 w-1.5 rounded-full bg-[#1d4ed8]"
                      aria-label="Plan ready"
                    />
                  )}
                  {item.id === 'whatif' && failedCount > 0 && (
                    <span className="font-mono text-xs tabular text-[#b91c1c]">
                      {failedCount}
                    </span>
                  )}
                </button>
              );
            })}
          </nav>
        </div>

        {/* Fictional Student Presets */}
        {presets.length > 0 && (
          <div className="mt-6">
            <div className="mb-2 px-2 text-xs font-normal text-[#737373]">
              Sample transcripts
            </div>
            <div className="space-y-1">
              {presets.map((preset) => {
                const isSelected = activePresetId === preset.id;
                const hasFail = preset.transcript.some(
                  (t) => t.status === 'FAILED' || t.grade === 'D' || t.grade === 'E',
                );
                return (
                  <button
                    key={preset.id}
                    type="button"
                    onClick={() => {
                      onSelectPreset(preset);
                      setMobileOpen(false);
                    }}
                    className={`flex h-8 w-full items-center justify-between rounded-lg px-2 text-left text-sm transition-colors duration-150 ${
                      isSelected
                        ? 'bg-[#171717]/[0.06] font-medium text-[#171717]'
                        : 'font-normal text-[#525252] hover:bg-[#171717]/[0.04] hover:text-[#171717]'
                    }`}
                  >
                    <span className="flex items-center gap-2.5 truncate">
                      <span
                        className="h-1.5 w-1.5 shrink-0 rounded-full"
                        style={{
                          backgroundColor: hasFail
                            ? '#b91c1c'
                            : isSelected
                              ? '#1d4ed8'
                              : '#a3a3a3',
                        }}
                      />
                      <span className="truncate">{preset.name}</span>
                    </span>
                    <span className="font-mono text-xs tabular text-[#737373]">
                      S{preset.current_semester}
                    </span>
                  </button>
                );
              })}
            </div>
          </div>
        )}
      </div>

      {/* Quiet Graph Meta Footer */}
      <div className="hairline-t pt-4">
        {health ? (
          <div className="space-y-1.5 px-2 text-xs text-[#737373]">
            <div className="flex items-center justify-between">
              <span className="flex items-center gap-2 text-[#525252]">
                <span
                  className="h-1.5 w-1.5 rounded-full"
                  style={{
                    backgroundColor: health.status === 'ok' ? '#15803d' : '#b45309',
                  }}
                />
                {health.reasoning_mode === 'live' ? 'Live graph' : 'Curriculum graph'}
              </span>
              <span className="font-mono tabular">
                {health.graph_stats.prerequisite_cycles} cycles
              </span>
            </div>
            <div className="flex items-center justify-between font-mono tabular">
              <span>{health.graph_stats.courses} courses</span>
              <span>{health.graph_stats.skills} skills</span>
            </div>
          </div>
        ) : (
          <div className="px-2 text-xs text-[#737373]">Connecting to API</div>
        )}
      </div>
    </div>
  );

  return (
    <>
      {/* Mobile Compact Header */}
      <div className="hairline-b sticky top-0 z-30 flex h-14 items-center justify-between bg-[#fafafa]/95 px-4 backdrop-blur lg:hidden">
        <div className="flex items-center gap-2.5">
          <button
            type="button"
            onClick={() => setMobileOpen((v) => !v)}
            aria-label="Toggle menu"
            className="flex h-9 w-9 items-center justify-center rounded-lg text-[#525252] transition-colors duration-150 hover:bg-[#171717]/[0.05] hover:text-[#171717]"
          >
            {mobileOpen ? <X size={18} strokeWidth={1.5} /> : <Menu size={18} strokeWidth={1.5} />}
          </button>
          <DependencyMark />
          <span className="text-[15px] font-semibold text-[#171717]">Study Path</span>
        </div>
        <span className="text-xs text-[#737373]">
          {NAV_ITEMS.find((item) => item.id === activeTab)?.label}
        </span>
      </div>

      {/* Mobile Slide Drawer */}
      {mobileOpen && (
        <div className="fixed inset-0 z-40 flex lg:hidden">
          <div
            className="fixed inset-0 bg-[#171717]/20"
            onClick={() => setMobileOpen(false)}
          />
          <aside className="hairline-r relative z-10 w-64 bg-[#f4f4f5]">
            {sidebarContent}
          </aside>
        </div>
      )}

      {/* Desktop Fixed Sidebar (256px) */}
      <aside className="hairline-r fixed inset-y-0 left-0 z-20 hidden w-64 bg-[#f4f4f5] lg:block">
        {sidebarContent}
      </aside>
    </>
  );
}
