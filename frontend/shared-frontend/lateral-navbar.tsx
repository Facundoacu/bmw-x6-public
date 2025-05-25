"use client";

import type React from "react";

import { useState, useEffect } from "react";
import Link from "next/link";
import { cn } from "@/lib/utils";
import { ChevronLeft, Menu, User, Search, X } from "lucide-react";

import { Button } from "@/components/ui/button";

export type NavItem = {
  title: string;
  href: string;
  icon: React.ReactNode;
  active?: boolean;
};

export type LateralNavbarProps = {
  userName?: string;
  userRole?: string;
  navItems: NavItem[];
  footerItems?: NavItem[];
  defaultCollapsed?: boolean;
  className?: string;
  logoComponent?: React.ReactNode;
  onCollapsedChange?: (collapsed: boolean) => void;
  darkMode?: boolean;
  mobileBreakpoint?: number;
};

export function LateralNavbarNavigation({
  userName = "Usuario",
  userRole = "Rol",
  navItems = [],
  footerItems = [],
  defaultCollapsed = false,
  className,
  logoComponent,
  onCollapsedChange,
  darkMode = true,
  mobileBreakpoint = 768,
}: LateralNavbarProps) {
  const [collapsed, setCollapsed] = useState(defaultCollapsed);
  //const [searchValue, setSearchValue] = useState("")
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
  const [isMobileView, setIsMobileView] = useState(false);

  // Handle responsive behavior
  useEffect(() => {
    const handleResize = () => {
      const mobile = window.innerWidth < mobileBreakpoint;
      setIsMobileView(mobile);

      // Close mobile menu when resizing to desktop
      if (!mobile && isMobileMenuOpen) {
        setIsMobileMenuOpen(false);
      }
    };

    // Initial check
    handleResize();

    // Add event listener
    window.addEventListener("resize", handleResize);

    // Cleanup
    return () => window.removeEventListener("resize", handleResize);
  }, [mobileBreakpoint, isMobileMenuOpen]);

  const toggleCollapsed = () => {
    const newCollapsed = !collapsed;
    setCollapsed(newCollapsed);
    onCollapsedChange?.(newCollapsed);
  };

  const toggleMobileMenu = () => {
    setIsMobileMenuOpen(!isMobileMenuOpen);
  };

  // Mobile hamburger button component
  const MobileMenuButton = () => (
    <Button
      variant="ghost"
      size="icon"
      onClick={toggleMobileMenu}
      className="lg:hidden"
      aria-label="Toggle menu"
    >
      <Menu className="h-6 w-6" />
    </Button>
  );

  // Desktop LateralNavbar
  const DesktopLateralNavbar = () => (
    <div
      className={cn(
        "hidden lg:flex flex-col h-full transition-all duration-300",
        collapsed ? "w-[90px]" : "w-[240px] absolute",
        darkMode ? "bg-[#0F1A30] text-white" : "bg-gray-100 text-gray-900",
        className
      )}
    >
      {/* Header with user info */}
      <div className="p-3 border-b border-opacity-20 border-gray-600">
        {logoComponent ? (
          <div
            className={cn("flex items-center", collapsed && "justify-center")}
          >
            {logoComponent}
          </div>
        ) : (
          <div
            className={cn(
              "flex items-center gap-3",
              collapsed && "justify-center"
            )}
          >
            <div className="w-8 h-8 rounded-full bg-gray-700 flex items-center justify-center">
              <User size={16} />
            </div>
            {!collapsed && (
              <div className="flex flex-col overflow-hidden">
                <span className="font-medium truncate">{userName}</span>
                <span className="text-xs opacity-70 truncate">{userRole}</span>
              </div>
            )}
          </div>
        )}
      </div>

      {/* Main navigation */}
      <nav className="flex-1 overflow-y-auto py-4">
        <ul className="space-y-1 px-2">
          {navItems.map((item, index) => (
            <li key={index}>
              <Link
                href={item.href}
                className={cn(
                  "flex items-center gap-3 px-3 py-2 rounded-md transition-colors",
                  item.active
                    ? darkMode
                      ? "bg-blue-900/40 text-blue-200"
                      : "bg-blue-100 text-blue-900"
                    : darkMode
                      ? "hover:bg-gray-800"
                      : "hover:bg-gray-200",
                  collapsed && "justify-center px-2"
                )}
              >
                <div
                  className={cn(
                    "flex-shrink-0",
                    item.active && "text-blue-400"
                  )}
                >
                  {item.icon}
                </div>
                {!collapsed && <span className="truncate">{item.title}</span>}
              </Link>
            </li>
          ))}
        </ul>
      </nav>

      {/* Footer navigation */}
      {footerItems.length > 0 && (
        <div className="mt-auto border-t border-opacity-20 border-gray-600 pt-2 pb-4">
          <ul className="space-y-1 px-2">
            {footerItems.map((item, index) => (
              <li key={index}>
                <Link
                  href={item.href}
                  className={cn(
                    "flex items-center gap-3 px-3 py-2 rounded-md transition-colors",
                    item.active
                      ? darkMode
                        ? "bg-blue-900/40 text-blue-200"
                        : "bg-blue-100 text-blue-900"
                      : darkMode
                        ? "hover:bg-gray-800"
                        : "hover:bg-gray-200",
                    collapsed && "justify-center px-2"
                  )}
                >
                  <div
                    className={cn(
                      "flex-shrink-0",
                      item.active && "text-blue-400"
                    )}
                  >
                    {item.icon}
                  </div>
                  {!collapsed && <span className="truncate">{item.title}</span>}
                </Link>
              </li>
            ))}
          </ul>
        </div>
      )}

      {/* Collapse toggle button */}
      <Button
        variant="ghost"
        size="icon"
        onClick={toggleCollapsed}
        className={cn(
          "self-end mb-2 mr-2",
          darkMode
            ? "text-gray-400 hover:text-white hover:bg-gray-800"
            : "text-gray-600 hover:text-gray-900 hover:bg-gray-200"
        )}
      >
        <ChevronLeft
          size={18}
          className={cn("transition-transform", collapsed && "rotate-180")}
        />
      </Button>
    </div>
  );

  // Mobile menu drawer
  const MobileMenu = () => (
    <>
      {/* Overlay */}
      {isMobileMenuOpen && (
        <div
          className="fixed inset-0 bg-black/50 z-40 lg:hidden"
          onClick={toggleMobileMenu}
          aria-hidden="true"
        />
      )}

      {/* Drawer */}
      <div
        className={cn(
          "fixed inset-y-0 left-0 z-50 w-[280px] flex flex-col transition-transform duration-300 ease-in-out transform lg:hidden",
          darkMode ? "bg-[#0F1A30] text-white" : "bg-gray-100 text-gray-900",
          isMobileMenuOpen ? "translate-x-0" : "-translate-x-full"
        )}
      >
        {/* Header with close button */}
        <div className="flex items-center justify-between p-4 border-b border-opacity-20 border-gray-600">
          {logoComponent ? (
            <div className="flex items-center">{logoComponent}</div>
          ) : (
            <div className="flex items-center gap-3">
              <div className="w-8 h-8 rounded-full bg-gray-700 flex items-center justify-center">
                <User size={16} />
              </div>
              <div className="flex flex-col overflow-hidden">
                <span className="font-medium truncate">{userName}</span>
                <span className="text-xs opacity-70 truncate">{userRole}</span>
              </div>
            </div>
          )}

          <Button
            variant="ghost"
            size="icon"
            onClick={toggleMobileMenu}
            className={cn(
              darkMode
                ? "text-gray-400 hover:text-white hover:bg-gray-800"
                : "text-gray-600 hover:text-gray-900 hover:bg-gray-200"
            )}
          >
            <X size={18} />
          </Button>
        </div>

        {/* Main navigation */}
        <nav className="flex-1 overflow-y-auto py-4">
          <ul className="space-y-1 px-2">
            {navItems.map((item, index) => (
              <li key={index}>
                <Link
                  href={item.href}
                  className={cn(
                    "flex items-center gap-3 px-3 py-3 rounded-md transition-colors",
                    item.active
                      ? darkMode
                        ? "bg-blue-900/40 text-blue-200"
                        : "bg-blue-100 text-blue-900"
                      : darkMode
                        ? "hover:bg-gray-800"
                        : "hover:bg-gray-200"
                  )}
                  onClick={() => setIsMobileMenuOpen(false)}
                >
                  <div
                    className={cn(
                      "flex-shrink-0",
                      item.active && "text-blue-400"
                    )}
                  >
                    {item.icon}
                  </div>
                  <span className="truncate">{item.title}</span>
                </Link>
              </li>
            ))}
          </ul>
        </nav>

        {/* Footer navigation */}
        {footerItems.length > 0 && (
          <div className="mt-auto border-t border-opacity-20 border-gray-600 pt-2 pb-4">
            <ul className="space-y-1 px-2">
              {footerItems.map((item, index) => (
                <li key={index}>
                  <Link
                    href={item.href}
                    className={cn(
                      "flex items-center gap-3 px-3 py-3 rounded-md transition-colors",
                      item.active
                        ? darkMode
                          ? "bg-blue-900/40 text-blue-200"
                          : "bg-blue-100 text-blue-900"
                        : darkMode
                          ? "hover:bg-gray-800"
                          : "hover:bg-gray-200"
                    )}
                    onClick={() => setIsMobileMenuOpen(false)}
                  >
                    <div
                      className={cn(
                        "flex-shrink-0",
                        item.active && "text-blue-400"
                      )}
                    >
                      {item.icon}
                    </div>
                    <span className="truncate">{item.title}</span>
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </>
  );

  return (
    <>
      <DesktopLateralNavbar />

      {/* Mobile menu */}
      {isMobileView && <MobileMenu />}

      {/* Export the mobile menu button so it can be placed in the header */}
      {isMobileView && <MobileMenuButton />}
    </>
  );
}
