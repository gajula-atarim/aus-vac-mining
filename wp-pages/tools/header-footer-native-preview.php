<?php
/*
 * Preview stage for the native header/footer contact lines. Creates (or
 * updates) a separate, unlinked page "header-footer-native-preview" showing the
 * Home native preview with the native header on top and the native footer at
 * the bottom (the site's own header/footer are hidden on that page only), and
 * appends the header/footer CSS block to site-fixes. The live header (37) and
 * footer (38) templates are NOT touched; it reports whether they are still the
 * copies the build was made from. Files sha1-checked; backup first.
 */
$base = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/a84df1c6be961c617322cfc08dcb898fbd5b00bc/wp-pages/header-footer-native/';
$want = array(
	'preview.json'               => '56fd5141ba619ad970024f40eeab6e5a3a112731',
	'header-footer-native.css'   => 'f9bfc9944a2cb9583004584101d61e303a5a82d3',
	'live-header.json'           => 'f82653db2f202f49cc054971ebe5656fd1621148',
	'live-footer.json'           => 'a92b70277faabf16c723dac90387f2128ce25491',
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
foreach ( array( 37 => 'live-header.json', 38 => 'live-footer.json' ) as $pid => $f ) {
	$live = json_decode( get_post_meta( $pid, '_elementor_data', true ), true );
	echo "template $pid: " . ( $live == json_decode( $got[ $f ], true ) ? 'same as repo copy' : 'DIFFERENT from repo copy' ) . "\n";
}
$cssf = get_stylesheet_directory() . '/assets/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css';
$css  = file_get_contents( $cssf );
if ( false === strpos( $css, 'Home page – native Elementor build' ) ) {
	echo "ABORT: site-fixes.css has no Home native block\n";
	return;
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css', $css );
/* drop an earlier header/footer block (up to the next block marker or the end), then append */
$mark = '/* ===== Header & footer – native Elementor build (Dec 2026) =====';
$p    = strpos( $css, $mark );
if ( false !== $p ) {
	$q   = strpos( $css, '/* =====', $p + strlen( $mark ) );
	$css = substr( $css, 0, $p ) . ( false === $q ? '' : substr( $css, $q ) );
}
file_put_contents( $cssf, rtrim( $css ) . "\n" . $got['header-footer-native.css'] );
echo 'site-fixes now sha1 ' . sha1_file( $cssf ) . "\n";

$src  = get_page_by_path( 'home-native-preview' );
$page = get_page_by_path( 'header-footer-native-preview' );
$id   = $page ? $page->ID : wp_insert_post( array( 'post_type' => 'page', 'post_status' => 'publish', 'post_title' => 'Header & footer (native preview)', 'post_name' => 'header-footer-native-preview' ) );
if ( ! $src || ! $id || is_wp_error( $id ) ) {
	echo "ABORT: could not create preview page\n";
	return;
}
foreach ( array( '_elementor_edit_mode', '_elementor_template_type', '_wp_page_template', '_elementor_version', '_elementor_page_settings' ) as $k ) {
	$v = get_post_meta( $src->ID, $k, true );
	if ( '' !== $v ) {
		update_post_meta( $id, $k, $v );
	}
}
update_post_meta( $id, '_elementor_data', wp_slash( $got['preview.json'] ) );
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\npreview: " . get_permalink( $id ) . " (id $id)\ndone\n";
