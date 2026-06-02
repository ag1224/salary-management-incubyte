import { cn } from "@/lib/utils";

export function Card({
  className,
  children,
}: {
  className?: string;
  children: React.ReactNode;
}) {
  return (
    <div className={cn("rounded-lg border bg-white p-6 shadow-sm", className)}>
      {children}
    </div>
  );
}

export function CardTitle({ children }: { children: React.ReactNode }) {
  return <h3 className="text-sm font-medium text-slate-500">{children}</h3>;
}

export function CardValue({ children }: { children: React.ReactNode }) {
  return <p className="mt-2 text-2xl font-semibold">{children}</p>;
}
