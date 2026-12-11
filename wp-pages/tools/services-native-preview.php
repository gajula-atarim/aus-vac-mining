<?php
/*
 * Preview stage for the native Services page: creates (or updates) a separate,
 * unlinked page "services-native-preview" with the native Elementor build and
 * writes the scoped CSS blocks for Company (refreshed: phone section spacing)
 * and Services to the end of the site-fixes file. The live Services (76) and
 * Company (75) pages are NOT touched. It also reports whether each live
 * Services section is still identical to the repo copy the build was made from.
 * Files sha1-checked; backup first.
 */
$base = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/a46dc3a631042504af10f6bbf28636a50607e6bc/wp-pages/';
$want = array(
	'services-native/data.json'           => 'd424124d847387ef17dfdeb4a95d172c013a3f1a',
	'services-native/services-native.css' => '521dadd3509f279fb11250380fc15506bc474f13',
	'company-native/company-native.css'   => 'a4b937297acbcd1a0472fa05c077a44a0b94b8f8',
);
$got = array();
foreach ( $want as $f => $sh ) {
	$r = wp_remote_get( $base . $f, array( 'timeout' => 60 ) );
	$b = is_wp_error( $r ) ? '' : wp_remote_retrieve_body( $r );
	if ( sha1( $b ) !== $sh ) {
		echo "ABORT: sha1 mismatch for $f\n";
		return;
	}
	$got[ $f ] = $b;
}
$js = file_get_contents( get_stylesheet_directory() . '/assets/ausvac-pages.js' );
if ( '876d9800ee79156337a75973f96082f2f9b99d89' !== sha1( $js ) ) {
	echo 'ABORT: live ausvac-pages.js is not the expected version (' . sha1( $js ) . ")\n";
	return;
}
$cssf = get_stylesheet_directory() . '/assets/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css';
$css  = file_get_contents( $cssf );
$mark = '/* ===== Company page – native Elementor build (Dec 2026) =====';
$p    = strpos( $css, $mark );
if ( false === $p || false === strpos( $css, 'Contact page – native Elementor build' ) ) {
	echo "ABORT: site-fixes.css has no Contact/Company native block\n";
	return;
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css', $css );
$css = rtrim( substr( $css, 0, $p ) );
file_put_contents( $cssf, $css . "\n" . rtrim( $got['company-native/company-native.css'], "\n" ) . "\n" . $got['services-native/services-native.css'] );

/* live Services sections vs. the repo copy the native build was made from */
$expect = array(
	'c32d6f6' => '4dbb3d04e66e119709e41fd038d0f3f48ee5f494', 'e59eac9' => 'fd00ec0e6e0a8e12df5c6db015b3d3ec55578132',
	'1faed24' => 'd94682ba81d66e09a7d8f1c252369e4068da0f82', '86ff3cf' => 'e5b919e717d135de04a2c5098c4a62c560a8821e',
	'e62812f' => '0b3e641c6e1b9403e10bf4c524038f25f75de774', 'cdae0f4' => 'e2b76b7216b6eabb20fb8a22d1d7c1a82b57d93f',
	'1a438a9' => '0238ce2aa3ca59b5417b2566d7875247c1b7fd04', '33621ec' => '4e707fd68551c689b65a83d4f2457564eaf23416',
);
$live = json_decode( get_post_meta( 76, '_elementor_data', true ), true );
foreach ( (array) $live[0]['elements'] as $el ) {
	$id = $el['id'];
	$ok = isset( $expect[ $id ] ) && sha1( (string) $el['settings']['html'] ) === $expect[ $id ];
	echo "live section $id: " . ( $ok ? 'same as repo' : 'DIFFERENT' ) . "\n";
}

$page = get_page_by_path( 'services-native-preview' );
$id   = $page ? $page->ID : wp_insert_post( array( 'post_type' => 'page', 'post_status' => 'publish', 'post_title' => 'Services (native preview)', 'post_name' => 'services-native-preview' ) );
if ( ! $id || is_wp_error( $id ) ) {
	echo "ABORT: could not create preview page\n";
	return;
}
update_post_meta( $id, '_elementor_edit_mode', 'builder' );
update_post_meta( $id, '_elementor_template_type', 'wp-page' );
update_post_meta( $id, '_wp_page_template', get_post_meta( 76, '_wp_page_template', true ) );
update_post_meta( $id, '_elementor_version', get_post_meta( 76, '_elementor_version', true ) );
$ps = get_post_meta( 76, '_elementor_page_settings', true );
if ( $ps ) {
	update_post_meta( $id, '_elementor_page_settings', $ps );
}
update_post_meta( $id, '_elementor_data', wp_slash( $got['services-native/data.json'] ) );
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\npreview: " . get_permalink( $id ) . " (id $id)\ndone\n";
