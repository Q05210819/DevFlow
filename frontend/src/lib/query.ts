// Shared TanStack Query defaults: reads are cheap to retry only on focus/reconnect
// events that matter, so polling and interactive reads stay quiet by default.
export const queryDefaults = {
  retry: false,
  refetchOnWindowFocus: false,
  refetchOnReconnect: false,
} as const;
