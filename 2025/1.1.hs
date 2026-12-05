import Debug.Trace

toInt xs = read xs :: Int

rotate a e =
    if tot == 0 then (tot, (snd a) + 1) else (tot, snd a)
    where
        prePreTot = (abs e) `mod` 100
        preTot = (fst a) + (if e < 0 then -prePreTot else prePreTot)
        tot = if preTot < 0 then 100 + preTot else (preTot `mod` 100)

rotate2 a e = trace ("Input: " ++ show (a, e)) $ do
    let oldTotal = fst a
    let zeroes = snd a
    let offset = if oldTotal == 0 then 0 else 0 -- temp
    let lastBrTot = oldTotal - ((abs e) `mod` 100)

    if e >= 0 then
        if e + oldTotal < 100 then
            -- return value is new total, zeroes
            (e + oldTotal, zeroes)
        else
            if e + oldTotal == 100 then
                (0, zeroes + 1)
            else
            (((e + oldTotal) `mod` 100), zeroes + (e `div` 100) + offset)
    else -- e < 0
        if e + oldTotal > 0 then
            (e + oldTotal, zeroes)
        else
            if e + oldTotal == 0 then
                (0, zeroes + 1)
            else
                -- this 100 + thing is the problem FIXME
                -- 6084 is wrong
                ((if lastBrTot < 0 then (100 + lastBrTot) else lastBrTot),
                    zeroes + ((abs e) `div` 100) + offset)

        -- for part 2 probs div 100 and see how many times it goes thru 0.
        -- so 801 will cross zero 8 times i think, -801 8 times
        -- also need to account for 50 - 60, dividing by 100 gives 0 but this does go thru 0, whille 40 does not
        -- so the algorithm should be:
        -- if tot + +X < 100:
        --     just return tot + x, no change to zeroes
        -- if tot + -X > 0:
        --     just return tot - x, no change to zeroes
        -- if tot + X >= 100:
        --     return ((tot + X) % 100), zeroes + (X // 100) + 1
        -- if tot + -X <= 0:
        --     return (100 + preTot), zeroes + ((abs X) // 100) + 1

        -- TODO ok that all didn't really work, probably best is to just enumerate every case and test on size of 1 inputs
        -- or just give up and compute every tick by hand...

main :: IO ()
main = do
    contents <- readFile "1.txt"
    let start = 50
    let prepared = map (\(x, y) -> if x == 'R' then y else -y) $
          map (\x -> (head x, toInt $ tail x)) $ lines contents

    -- 1
    let rots = foldl rotate (start, 0) prepared
    print $ snd rots

    -- 2
    let rots2 = foldl rotate2 (start, 0) prepared
    print $ snd rots2
