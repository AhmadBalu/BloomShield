import { Evidence } from "@/components/evidence";
import { Fci } from "@/components/fci";
import { Hero } from "@/components/hero";
import { Problem } from "@/components/problem";
import { ResponseDemo } from "@/components/response-demo";
import { SiteFooter } from "@/components/site-footer";
import { SiteNav } from "@/components/site-nav";
import { System } from "@/components/system";

export default function Home() {
  return (
    <>
      <SiteNav />
      <main>
        <Hero />
        <Problem />
        <System />
        <Fci />
        <ResponseDemo />
        <Evidence />
      </main>
      <SiteFooter />
    </>
  );
}
