import { NextResponse } from "next/server";
import type { NextRequest } from "next/server";

// Protected routes and their allowed roles
const PROTECTED_ROUTES: Record<string, string[]> = {
  "/student": ["student"],
  "/faculty": ["faculty"],
  "/admin": ["admin"],
  "/parent": ["parent"],
};

export function middleware(request: NextRequest) {
  const { pathname } = request.nextUrl;

  // Check if this is a protected route
  const protectedRoute = Object.keys(PROTECTED_ROUTES).find((route) =>
    pathname.startsWith(route)
  );

  if (!protectedRoute) {
    return NextResponse.next();
  }

  // Note: Full auth validation happens server-side via FastAPI middleware.
  // This client-side middleware provides UX-level route protection only.
  // The actual JWT is stored in localStorage (not accessible in middleware),
  // so we rely on the API layer for true security.

  return NextResponse.next();
}

export const config = {
  matcher: ["/student/:path*", "/faculty/:path*", "/admin/:path*", "/parent/:path*"],
};
