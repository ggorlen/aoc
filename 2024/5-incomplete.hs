import qualified Data.Text as T

split :: String -> String -> [String]
split delim x = map T.unpack $ T.splitOn (T.pack delim) $ T.pack x

main :: IO ()
main = do
    contents <- readFile "5.txt"
    let line = lines contents
    let ordering = map (\x -> split "|" x) $ takeWhile (\x -> x /= "") line
    let updates = map (\x -> split "," x) $ tail $ dropWhile (\x -> x /= "") line
    print $ sum $ map (\x -> read x :: Int) $
        map (\x -> head $ drop ((length x) `div` 2) x) $ filter (\update ->
          not $ any (\(i, x) ->
            any (\y -> (any (\[before, after] -> y == before && x == after) ordering)
            ) (drop (i + 1) update)
          ) $ zip [0..] update
      ) updates

    -- for part 2, we want something like:
    -- for x in ordering:
    --    loop from the back and put X immediately after the first element (from the back) which it needs to be after... or maybe this runs into transitive dep issues?

    -- I think we may actually need a topological sort https://stackoverflow.com/questions/21675925/topological-sort-in-haskell
    --         
    -- [[[],[],[],[]],[[],[],[]],[[],[]],[[]],[]]
    -- [[[],[],[],[]],[[],[],[]],[[],[]],[[]],[]]
    -- [[[],[]],[[]],[]]
    -- [[[["97","75"]],[],[],[]],[[],[],[]],[[],[]],[[]],[]]
    -- [[[],[]],[[["29","13"]]],[]]
    -- [[[],[],[],[]],[[["75","13"]],[["29","13"]],[["47","13"]]],[[],[]],[[["47","29"]]],[]]

    -- part 1:
    --for update in updates:
    --    for x in update:
    --        for y in update (starting from x, so that x is before y):
    --            for [before, after] in ordering[x]:
    --                  if y == before and x == after:
    --                       FAIL
    --    if not failed:
    --        sum += mid value
