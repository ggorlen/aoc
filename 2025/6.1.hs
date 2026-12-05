import Data.List (transpose)

operate xs = do
    if op == "+" then
        sum operands
    else
        product operands
    where
        op = head xs
        operands = map (\x -> read x :: Int) $ tail xs

main :: IO ()
main = do
    contents <- readFile "6.txt"

    -- part 1
    print $ sum $ map operate $ map reverse $ transpose $ map words $ lines contents
