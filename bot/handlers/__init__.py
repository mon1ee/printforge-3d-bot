from handlers import fallback, faq, order, services, start

# Order matters: fallback must be last
routers = [
    start.router,
    services.router,
    faq.router,
    order.router,
    fallback.router,
]