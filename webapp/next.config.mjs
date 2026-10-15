/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // keep memory tight on small VPS builds
  experimental: { cpus: 2 },
  eslint: { ignoreDuringBuilds: true },
};
export default nextConfig;