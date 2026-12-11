<?php
/*
 * Remove the header/footer preview-only CSS rule from site-fixes.css (its
 * preview page is gone, so the rule matches nothing). The live file must be
 * the expected version; the result must equal the repo copy. Backup first.
 */
$f   = get_stylesheet_directory() . '/assets/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css';
$css = file_get_contents( $f );
if ( sha1( $css ) !== '10efceb81fc73885a92419617cba0f4c035c8ed9' ) {
	echo 'ABORT: live site-fixes.css is not the expected version (' . sha1( $css ) . ")\n";
	return;
}
$cut = "/* preview page only: hide the site header/footer so the native copies show */\nbody:has(.hn-hf-preview) #masthead, body:has(.hn-hf-preview) #colophon, body:has(.hn-hf-preview) footer.ehf-footer{ display:none !important; }\n";
if ( 1 !== substr_count( $css, $cut ) ) {
	echo "ABORT: rule not found exactly once\n";
	return;
}
$new = str_replace( $cut, '', $css );
if ( sha1( $new ) !== '3279722fbffe87f95b016839f53ed9d1bcc69c32' ) {
	echo "ABORT: result does not match the repo copy\n";
	return;
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css', $css );
file_put_contents( $f, $new );
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo 'site-fixes now sha1 ' . sha1_file( $f ) . "\nbackup: $bk\ndone\n";
