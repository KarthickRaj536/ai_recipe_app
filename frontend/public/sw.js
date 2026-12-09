self.addEventListener("push", (event) => {
  const data = event.data ? event.data.json() : {};
  const title = data.title || "Pantry Expiry Alert";
  const options = {
    body: data.body || "You have pantry items expiring soon.",
    icon: "/blue-logo.png",
    data: { url: data.url || "/pantry" },
  };
  event.waitUntil(self.registration.showNotification(title, options));
});

self.addEventListener("notificationclick", (event) => {
  event.notification.close();
  const targetUrl = event.notification.data?.url || "/pantry";
  event.waitUntil(clients.openWindow(targetUrl));
});
