# Base R only. Use bounded chunks to avoid copies of 62 million rows.
path <- commandArgs(trailingOnly=TRUE)[1]
o <- new.env()
load(file.path(path,'objects.RData'),envir=o)
a <- o$erp
stopifnot(nrow(a)==62694214)
cols <- c('subj','task_num','trial_num','obj_type','rk_judg')
b <- as.data.frame(o$rkj)[,c(cols,'rt_conf','rt_rkj')]
rm(o)
gc()
chunks <- list()
for(start in seq(1,nrow(a),by=250000)){
 i <- start:min(nrow(a),start+249999)
 t <- a$time[i]
 e <- as.character(a$electrode[i])
 f <- t>=300 & t<500 & e %in% c('F3','Fz','F4')
 l <- t>=500 & t<900 & e %in% c('P3','Pz','P4')
 ix <- i[f|l]
 z <- data.frame(lapply(cols,function(k) a[[k]][ix]))
 names(z) <- cols
 z$region <- ifelse(f[f|l],'frontal','parietal')
 z$amp <- a$amp[ix]
 z$time <- a$time[ix]
 chunks[[length(chunks)+1]] <- z
}
rm(a);gc()
z <- do.call(rbind,chunks)
print(tapply(z$time,z$region,range))
print(table(z$obj_type,z$rk_judg))
key <- function(x)do.call(paste,c(unname(as.list(x[cols])),sep=':'))
stopifnot(!anyDuplicated(key(b)))
ix <- match(key(z),key(b))
stopifnot(!anyNA(ix))
for(r in c('frontal','parietal')){
 keep <- z$region==r
 v <- tapply(z$amp[keep],ix[keep],mean)
 print(table(table(ix[keep])))
 b[[r]] <- NA_real_
 b[[r]][as.integer(names(v))] <- v
}
write.csv(b,file.path(path,'objects.csv'),row.names=FALSE)
