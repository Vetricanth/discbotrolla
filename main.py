import keep_alive
keep_alive.keep_alive()
import discord
from discord.ext import commands
import random
import re # Regular Expressions module for parsing text

# 1. SETUP
# We need to enable message_content intent so the bot can read what you type
intents = discord.Intents.default()
intents.message_content = True

# We set the prefix to "/" so it reacts to "/r"
bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot is logged in as {bot.user}')

# 2. THE ROLL COMMAND
@bot.command(name='r')
async def roll(ctx, dice_string: str):
    """
    Rolls dice in the format XdY or XdYpZ
    Example: 1d4, 3d37, 1d3p1
    """
    try:
        # Lowercase the string to handle '1D4' or '1d4'
        dice_string = dice_string.lower()

        # 3. PARSING LOGIC (Regex)
        # This looks for:
        # Group 1: Digits (number of dice)
        # 'd'
        # Group 2: Digits (number of sides)
        # Optional Group 3: 'p' followed by Digits (modifier)
        pattern = r'(\d+)d(\d+)(?:p(\d+))?'
        match = re.match(pattern, dice_string)

        if not match:
            await ctx.send("Invalid format! Use `NdS` or `NdSpM` (e.g., 1d4, 1d3p1)")
            return

        # Extract data from the regex match
        num_dice = int(match.group(1))
        num_sides = int(match.group(2))
        
        # If group 3 exists, use it. If not, modifier is 0.
        modifier = int(match.group(3)) if match.group(3) else 0

        # Safety Check: Prevent massive calculations that crash the bot
        if num_dice > 100 or num_sides > 1000:
            await ctx.send("Whoa! That's too many dice (max 100) or sides (max 1000).")
            return

        # 4. ROLLING LOGIC
        rolls = [random.randint(1, num_sides) for _ in range(num_dice)]
        total_sum = sum(rolls) + modifier

        # 5. OUTPUT FORMATTING
        # We prepare a text showing the individual rolls and the calculation
        rolls_str = ', '.join(map(str, rolls))
        
        if modifier > 0:
            result_msg = f"🎲 **{total_sum}** (Rolls: `[{rolls_str}]` + {modifier})"
        else:
            result_msg = f"🎲 **{total_sum}** (Rolls: `[{rolls_str}]`)"

        await ctx.send(result_msg)

    except Exception as e:
        print(f"Error: {e}")
        await ctx.send("Something went wrong parsing that roll.")

# 6. RUN THE BOT
# Replace 'YOUR_TOKEN_HERE' with your actual Discord Bot Token
bot.run('YOUR_TOKEN_HERE')