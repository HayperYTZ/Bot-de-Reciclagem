import os

import discord
from discord.ext import commands

from bot_logic import (
    find_category,
    find_item,
    format_categories,
    format_category_items,
    format_item_response,
    format_items_by_category,
    suggest_items,
)


PREFIX = "$"

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents, help_command=None)


@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")


@bot.command(name="ajuda", aliases=["help"])
async def ajuda(ctx):
    await ctx.send(
        "**Bot de decomposicao de itens domesticos**\n"
        f"`{PREFIX}tempo <item>` - mostra quanto tempo o item leva para se decompor.\n"
        f"`{PREFIX}itens` - mostra os itens separados por categoria.\n"
        f"`{PREFIX}categorias` - mostra as categorias cadastradas.\n"
        f"`{PREFIX}categoria <categoria>` - mostra os itens de uma categoria.\n"
        f"Exemplo: `{PREFIX}tempo garrafa pet`"
    )


@bot.command(name="tempo", aliases=["decompoe", "decomposicao", "item"])
async def tempo(ctx, *, item=None):
    if not item:
        await ctx.send(
            f"Digite um item depois do comando. Exemplo: `{PREFIX}tempo lata de aluminio`"
        )
        return

    found_item = find_item(item)
    if found_item:
        await ctx.send(format_item_response(found_item))
        return

    suggestions = suggest_items(item)
    if suggestions:
        await ctx.send(
            "Nao encontrei esse item. Voce quis dizer: "
            + ", ".join(f"`{suggestion}`" for suggestion in suggestions)
            + "?"
        )
        return

    await ctx.send(
        f"Nao encontrei esse item. Use `{PREFIX}itens` para ver a lista cadastrada."
    )


@bot.command(name="itens")
async def itens(ctx):
    await ctx.send("**Itens cadastrados por categoria:**\n" + format_items_by_category())


@bot.command(name="categorias")
async def categorias(ctx):
    await ctx.send("**Categorias cadastradas:**\n" + format_categories())


@bot.command(name="categoria", aliases=["cat"])
async def categoria(ctx, *, category=None):
    if not category:
        await ctx.send(
            f"Digite uma categoria. Exemplo: `{PREFIX}categoria plasticos`\n"
            + format_categories()
        )
        return

    category_key = find_category(category)
    if not category_key:
        await ctx.send(
            "Nao encontrei essa categoria. As categorias disponiveis sao:\n"
            + format_categories()
        )
        return

    await ctx.send(format_category_items(category_key))


def main():
    token = os.getenv("DISCORD_TOKEN")

    if not token:
        raise RuntimeError(
            "Defina a variavel de ambiente DISCORD_TOKEN com o token do seu bot."
        )

    bot.run(token)


if __name__ == "__main__":
    main()
