// NeoForge-only build for Minecraft 26.3. Upstream builds common + fabric + neoforge with the Resourceful
// Gradle plugins; this port compiles the common and neoforge sources as one ModDevGradle project.

plugins {
    java
    id("net.neoforged.moddev") version "2.0.148"
}

val mcVersion = property("mc_version") as String
val javaVersion = (property("java_version") as String).toInt()

group = property("group") as String
version = "${property("version")}+$mcVersion"
base.archivesName = "chipped-neoforge-$mcVersion"

java {
    toolchain.languageVersion = JavaLanguageVersion.of(javaVersion)
}

repositories {
    maven("https://maven.teamresourceful.com/repository/maven-public/")
    maven("https://maven.blamejared.com/")
}

sourceSets.main {
    java.setSrcDirs(listOf("common/src/main/java", "neoforge/src/main/java"))
    resources.setSrcDirs(listOf(
        "common/src/main/resources", "common/src/main/generated/resources", "neoforge/src/main/resources"))
}

neoForge {
    version = property("neoforge_version") as String

    mods {
        register("chipped") {
            sourceSet(sourceSets.main.get())
        }
    }

    runs {
        register("client") {
            client()
            gameDirectory = file("run/client")
        }
        // dev smoke test: joins run/client/saves/chippedtest directly
        register("clientWorld") {
            client()
            gameDirectory = file("run/client")
            programArguments.addAll("--quickPlaySingleplayer", "chippedtest")
        }
        register("server") {
            server()
            gameDirectory = file("run/server")
            programArgument("--nogui")
        }
    }
}

dependencies {
    implementation("com.teamresourceful.resourcefullib:resourcefullib-neoforge-$mcVersion:${property("resourcefullib_version")}")
    implementation("earth.terrarium.athena:athena-neoforge-$mcVersion:${property("athena_version")}")

    compileOnly("mezz.jei:jei-$mcVersion-common-api:${property("jei_version")}")
    runtimeOnly("mezz.jei:jei-$mcVersion-neoforge:${property("jei_version")}")
}

tasks.withType<JavaCompile>().configureEach {
    options.encoding = "UTF-8"
    options.release = javaVersion
    options.compilerArgs.addAll(listOf("-Xmaxerrs", "1000"))
}

tasks.jar {
    isZip64 = true
    exclude("**/ctm/*.png") // CTM source textures are not used at runtime (upstream excludes them too).
    exclude(".cache/**")
}

tasks.processResources {
    duplicatesStrategy = DuplicatesStrategy.EXCLUDE
    exclude(".cache/**")
    filesMatching("META-INF/neoforge.mods.toml") {
        expand("version" to project.version)
    }
}
