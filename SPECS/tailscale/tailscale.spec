# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tailscale
%define go_import_path  tailscale.com

Name:           tailscale
Version:        1.104.7
Release:        %autorelease
Summary:        WireGuard-based mesh VPN
License:        BSD-3-Clause
URL:            https://tailscale.com
VCS:            git:https://github.com/tailscale/tailscale
#!RemoteAsset:  sha256:fa1c922b33d0f6db6b073800d7a62fa84081323d247b21547c63a98ed7ecac14
Source0:        https://github.com/tailscale/tailscale/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:    golang

# Avoid a race between starting and stopping the stat cache cleaner.
Patch1000:      1000-fix-stat-cache-cleaner-race.patch

# Preserve module runtime defaults when building in GOPATH.
Patch2000:      2000-preserve-upstream-go-runtime-defaults.patch
Patch2001:      2001-test-system-go-version.patch
Patch2002:      2002-test-offline-gopath-fixtures.patch
Patch2003:      2003-use-local-tls-fixtures-and-probe-proc.patch
Patch2004:      2004-test-system-shell-and-gopath-metadata.patch
# Distinguish Raft authorization by a decoded RPC response, not close error types.
Patch2006:      2006-test-raft-authorization-with-valid-rpc.patch

# Upstream short mode omits tests requiring external servers or virtual machines.
# Test the complete reusable source with its default feature set. The installed
# binaries disable self-updates and are exercised separately below.
BuildOption(check):  -short
# OBS has no external DNS and denies directed broadcasts and sendmmsg (EPERM).
BuildOption(check):  -skip '^TestNodeAddrResolve$|^TestBroadcastDst$|^TestNetworkSendErrors$/^network-down$'

BuildRequires:  go >= 1.27.4
BuildRequires:  go-rpm-macros
BuildRequires:  systemd-rpm-macros
BuildRequires:  git-core
BuildRequires:  clang
BuildRequires:  llvm
BuildRequires:  go(fyne.io/systray)
BuildRequires:  go(github.com/Kodeworks/golang-image-ico)
BuildRequires:  go(github.com/atotto/clipboard)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/config)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/feature/ec2/imds)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/feature/s3/manager)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/ec2)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/s3)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/ssm)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/sts)
BuildRequires:  go(github.com/aws/smithy-go)
BuildRequires:  go(github.com/axiomhq/hyperloglog)
BuildRequires:  go(github.com/bradfitz/monogok)
BuildRequires:  go(github.com/chromedp/cdproto)
BuildRequires:  go(github.com/chromedp/chromedp)
BuildRequires:  go(github.com/cilium/ebpf)
BuildRequires:  go(github.com/coder/websocket)
BuildRequires:  go(github.com/coreos/go-iptables)
BuildRequires:  go(github.com/creachadair/mds)
BuildRequires:  go(github.com/creachadair/msync)
BuildRequires:  go(github.com/creachadair/taskgroup)
BuildRequires:  go(github.com/creack/pty)
BuildRequires:  go(github.com/digitalocean/go-smbios)
BuildRequires:  go(github.com/diskfs/go-diskfs)
BuildRequires:  go(github.com/distribution/reference)
BuildRequires:  go(github.com/djherbis/times)
BuildRequires:  go(github.com/evanw/esbuild)
BuildRequires:  go(github.com/fatih/color)
BuildRequires:  go(github.com/fogleman/gg)
BuildRequires:  go(github.com/frankban/quicktest)
BuildRequires:  go(github.com/fxamacker/cbor/v2)
BuildRequires:  go(github.com/gaissmai/bart)
BuildRequires:  go(github.com/go-json-experiment/json)
BuildRequires:  go(github.com/go4org/hashtriemap)
BuildRequires:  go(github.com/godbus/dbus/v5)
BuildRequires:  go(github.com/golang/groupcache)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/go-tpm)
BuildRequires:  go(github.com/google/gopacket)
BuildRequires:  go(github.com/google/nftables)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/goreleaser/nfpm/v2)
BuildRequires:  go(github.com/gorilla/csrf)
BuildRequires:  go(github.com/hashicorp/go-hclog)
BuildRequires:  go(github.com/hashicorp/raft)
BuildRequires:  go(github.com/hashicorp/raft-boltdb/v2)
BuildRequires:  go(github.com/hdevalence/ed25519consensus)
BuildRequires:  go(github.com/huin/goupnp)
BuildRequires:  go(github.com/illarion/gonotify/v3)
BuildRequires:  go(github.com/insomniacslk/dhcp)
BuildRequires:  go(github.com/jellydator/ttlcache/v3)
BuildRequires:  go(github.com/jsimonetti/rtnetlink)
BuildRequires:  go(github.com/kballard/go-shellquote)
BuildRequires:  go(github.com/kdomanski/iso9660)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/kortschak/wol)
BuildRequires:  go(github.com/mattn/go-colorable)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/mdlayher/genetlink)
BuildRequires:  go(github.com/mdlayher/netlink)
BuildRequires:  go(github.com/mdlayher/sdnotify)
BuildRequires:  go(github.com/mdlayher/socket)
BuildRequires:  go(github.com/miekg/dns)
BuildRequires:  go(github.com/mitchellh/go-ps)
BuildRequires:  go(github.com/peterbourgon/ff/v3)
BuildRequires:  go(github.com/pires/go-proxyproto)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/pkg/sftp)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/prometheus/client_model)
BuildRequires:  go(github.com/prometheus/common)
BuildRequires:  go(github.com/robert-nix/ansihtml)
BuildRequires:  go(github.com/safchain/ethtool)
BuildRequires:  go(github.com/skip2/go-qrcode)
BuildRequires:  go(github.com/sourcegraph/go-diff)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/studio-b12/gowebdav)
BuildRequires:  go(github.com/tailscale/gliderssh)
BuildRequires:  go(github.com/tailscale/goexpect)
BuildRequires:  go(github.com/tailscale/golang-x-crypto)
BuildRequires:  go(github.com/tailscale/hujson)
BuildRequires:  go(github.com/tailscale/netlink)
BuildRequires:  go(github.com/tailscale/peercred)
BuildRequires:  go(github.com/tailscale/web-client-prebuilt)
BuildRequires:  go(github.com/tailscale/wireguard-go)
BuildRequires:  go(github.com/tailscale/xnet)
BuildRequires:  go(github.com/toqueteos/webbrowser)
BuildRequires:  go(github.com/u-root/u-root)
BuildRequires:  go(github.com/ulikunitz/xz)
BuildRequires:  go(github.com/vishvananda/netns)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(go4.org/mem)
BuildRequires:  go(go4.org/netipx)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(golang.zx2c4.com/wireguard)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(gvisor.dev/gvisor)
BuildRequires:  go(k8s.io/api) >= 0.37.0
BuildRequires:  go(k8s.io/apiextensions-apiserver)
BuildRequires:  go(k8s.io/apimachinery) >= 0.37.0
BuildRequires:  go(k8s.io/apiserver)
BuildRequires:  go(k8s.io/client-go) >= 0.37.0
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/controller-runtime)
BuildRequires:  go(sigs.k8s.io/yaml)
BuildRequires:  go(software.sslmate.com/src/go-pkcs12)
BuildRequires:  go(tailscale.com/client/tailscale/v2)

Requires:       ca-certificates
Requires:       coreutils
Requires:       desktop-file-utils
Requires:       findutils
Requires:       glibc
Requires:       iproute2
Requires:       iptables
Requires:       iputils
Requires:       kmod
Requires:       openssh-clients
Requires:       policycoreutils
Requires:       procps
Requires:       selinux-tools
Requires:       sudo
Requires:       systemd
Requires:       util-linux
Requires:       wireshark
Requires:       xdg-utils

%description
Tailscale connects devices over an encrypted WireGuard mesh network with
identity-based access control, NAT traversal, subnet routing and SSH support.
This package contains the command-line client and node agent.

%package     -n go-tailscale
Summary:        Go source for Tailscale
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}

Requires:       go(fyne.io/systray)
Requires:       go(github.com/Kodeworks/golang-image-ico)
Requires:       go(github.com/atotto/clipboard)
Requires:       go(github.com/aws/aws-sdk-go-v2)
Requires:       go(github.com/aws/aws-sdk-go-v2/config)
Requires:       go(github.com/aws/aws-sdk-go-v2/feature/ec2/imds)
Requires:       go(github.com/aws/aws-sdk-go-v2/feature/s3/manager)
Requires:       go(github.com/aws/aws-sdk-go-v2/service/ec2)
Requires:       go(github.com/aws/aws-sdk-go-v2/service/s3)
Requires:       go(github.com/aws/aws-sdk-go-v2/service/ssm)
Requires:       go(github.com/aws/aws-sdk-go-v2/service/sts)
Requires:       go(github.com/aws/smithy-go)
Requires:       go(github.com/axiomhq/hyperloglog)
Requires:       go(github.com/bradfitz/monogok)
Requires:       go(github.com/cilium/ebpf)
Requires:       go(github.com/coder/websocket)
Requires:       go(github.com/coreos/go-iptables)
Requires:       go(github.com/creachadair/mds)
Requires:       go(github.com/creachadair/msync)
Requires:       go(github.com/creachadair/taskgroup)
Requires:       go(github.com/creack/pty)
Requires:       go(github.com/digitalocean/go-smbios)
Requires:       go(github.com/diskfs/go-diskfs)
Requires:       go(github.com/distribution/reference)
Requires:       go(github.com/djherbis/times)
Requires:       go(github.com/evanw/esbuild)
Requires:       go(github.com/fatih/color)
Requires:       go(github.com/fogleman/gg)
Requires:       go(github.com/fxamacker/cbor/v2)
Requires:       go(github.com/gaissmai/bart)
Requires:       go(github.com/go-json-experiment/json)
Requires:       go(github.com/go4org/hashtriemap)
Requires:       go(github.com/godbus/dbus/v5)
Requires:       go(github.com/golang/groupcache)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/google/go-tpm)
Requires:       go(github.com/google/gopacket)
Requires:       go(github.com/google/nftables)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/gorilla/csrf)
Requires:       go(github.com/hashicorp/go-hclog)
Requires:       go(github.com/hashicorp/raft)
Requires:       go(github.com/hashicorp/raft-boltdb/v2)
Requires:       go(github.com/hdevalence/ed25519consensus)
Requires:       go(github.com/huin/goupnp)
Requires:       go(github.com/illarion/gonotify/v3)
Requires:       go(github.com/insomniacslk/dhcp)
Requires:       go(github.com/jellydator/ttlcache/v3)
Requires:       go(github.com/jsimonetti/rtnetlink)
Requires:       go(github.com/kballard/go-shellquote)
Requires:       go(github.com/kdomanski/iso9660)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/kortschak/wol)
Requires:       go(github.com/mattn/go-colorable)
Requires:       go(github.com/mattn/go-isatty)
Requires:       go(github.com/mdlayher/genetlink)
Requires:       go(github.com/mdlayher/netlink)
Requires:       go(github.com/mdlayher/sdnotify)
Requires:       go(github.com/mdlayher/socket)
Requires:       go(github.com/mitchellh/go-ps)
Requires:       go(github.com/peterbourgon/ff/v3)
Requires:       go(github.com/pires/go-proxyproto)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/pkg/sftp)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(github.com/prometheus/client_model)
Requires:       go(github.com/prometheus/common)
Requires:       go(github.com/robert-nix/ansihtml)
Requires:       go(github.com/safchain/ethtool)
Requires:       go(github.com/skip2/go-qrcode)
Requires:       go(github.com/sourcegraph/go-diff)
Requires:       go(github.com/tailscale/gliderssh)
Requires:       go(github.com/tailscale/hujson)
Requires:       go(github.com/tailscale/netlink)
Requires:       go(github.com/tailscale/peercred)
Requires:       go(github.com/tailscale/web-client-prebuilt)
Requires:       go(github.com/tailscale/wireguard-go)
Requires:       go(github.com/tailscale/xnet)
Requires:       go(github.com/toqueteos/webbrowser)
Requires:       go(github.com/u-root/u-root)
Requires:       go(github.com/ulikunitz/xz)
Requires:       go(go.uber.org/zap)
Requires:       go(go4.org/mem)
Requires:       go(go4.org/netipx)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/mod)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/text)
Requires:       go(golang.org/x/time)
Requires:       go(golang.org/x/tools)
Requires:       go(gvisor.dev/gvisor)
Requires:       go(k8s.io/api) >= 0.37.0
Requires:       go(k8s.io/apiextensions-apiserver)
Requires:       go(k8s.io/apimachinery) >= 0.37.0
Requires:       go(k8s.io/apiserver)
Requires:       go(k8s.io/client-go) >= 0.37.0
Requires:       go(k8s.io/utils)
Requires:       go(sigs.k8s.io/controller-runtime)
Requires:       go(sigs.k8s.io/yaml)
Requires:       go(software.sslmate.com/src/go-pkcs12)
Requires:       go(tailscale.com/client/tailscale/v2)

%description -n go-tailscale
This package contains Tailscale's reusable Go packages, including its client
APIs, networking components and embedded userspace networking support.

%prep
%autosetup -p1
# Match release/dist/unixpkgs: the Linux package ships tailscale and tailscaled.
# Retain testwrapper and tsconnect helpers imported by the library test suites.
find cmd -mindepth 1 -maxdepth 1 -type d \
    ! -name tailscale ! -name tailscaled ! -name testwrapper ! -name tsconnect \
    -exec rm -rf {} +
# These trees are upstream toolchain bootstrapping and release automation.
rm -rf tool release
%go_prep

%build
%go_common
export GOTOOLCHAIN=local
# Rebuild the embedded XDP objects from their checked-in C source.
(cd %{_builddir}/go/src/%{go_import_path}/derp/xdp && go generate .)
cp %{_builddir}/go/src/%{go_import_path}/derp/xdp/bpf_bpf*.go derp/xdp/
cp %{_builddir}/go/src/%{go_import_path}/derp/xdp/bpf_bpf*.o derp/xdp/
ldflags="-X tailscale.com/version.shortStamp=%{version} -X tailscale.com/version.longStamp=%{version}-openruyi"
# Package updates are managed by openRuyi, not the upstream binary downloader.
go build -v -buildmode=pie -trimpath -tags=ts_omit_clientupdate -ldflags "$ldflags" -o tailscale %{go_import_path}/cmd/tailscale
go build -v -buildmode=pie -trimpath -tags=ts_omit_clientupdate -ldflags "$ldflags" -o tailscaled %{go_import_path}/cmd/tailscaled

%install -a
install -Dpm0755 tailscaled %{buildroot}%{_sbindir}/tailscaled
install -Dpm0644 cmd/tailscaled/tailscaled.defaults \
    %{buildroot}%{_sysconfdir}/default/tailscaled
for unit in tailscaled.service tailscale-online.target tailscale-wait-online.service; do
    install -Dpm0644 cmd/tailscaled/$unit %{buildroot}%{_unitdir}/$unit
done
install -d -m0700 %{buildroot}%{_localstatedir}/lib/tailscale
install -d -m0750 %{buildroot}%{_localstatedir}/cache/tailscale

install -d %{buildroot}%{_datadir}/bash-completion/completions
install -d %{buildroot}%{_datadir}/fish/vendor_completions.d
install -d %{buildroot}%{_datadir}/zsh/site-functions
./tailscale completion bash > %{buildroot}%{_datadir}/bash-completion/completions/tailscale
./tailscale completion fish > %{buildroot}%{_datadir}/fish/vendor_completions.d/tailscale.fish
./tailscale completion zsh > %{buildroot}%{_datadir}/zsh/site-functions/_tailscale

rm -f tailscale tailscaled
%buildsystem_golangmodules_install
# Preserve the upstream macOS fixture during testing; omit it from noarch source.
rm -f %{buildroot}%{go_sys_gopath}/%{go_import_path}/tstest/tailmac/Swift/TailMac/main

%check -p
export GODEBUG=httpmuxgo121=0
%{buildroot}%{_bindir}/tailscale version --json
%{buildroot}%{_sbindir}/tailscaled --version
# Exercise the installed client and userspace daemon without a tailnet login.
smoke_dir=$(mktemp -d)
%{buildroot}%{_sbindir}/tailscaled --tun=userspace-networking --state=mem: \
    --statedir="$smoke_dir" --socket="$smoke_dir/tailscaled.sock" \
    --port=0 --no-logs-no-support > "$smoke_dir/tailscaled.log" 2>&1 &
daemon_pid=$!
trap 'if kill -0 "$daemon_pid" 2>/dev/null; then kill "$daemon_pid"; wait "$daemon_pid"; fi; rm -rf "$smoke_dir"' EXIT
for attempt in $(seq 1 30); do
    if %{buildroot}%{_bindir}/tailscale --socket="$smoke_dir/tailscaled.sock" \
        status --json > "$smoke_dir/status.json" \
        && grep -q '"BackendState": "NeedsLogin"' "$smoke_dir/status.json"; then
        break
    fi
    sleep 1
done
cat "$smoke_dir/tailscaled.log"
grep '"BackendState": "NeedsLogin"' "$smoke_dir/status.json"
kill "$daemon_pid"
wait "$daemon_pid"
trap - EXIT
rm -rf "$smoke_dir"

%post
%systemd_post tailscaled.service tailscale-wait-online.service

%preun
%systemd_preun tailscaled.service tailscale-wait-online.service

%postun
%systemd_postun_with_restart tailscaled.service tailscale-wait-online.service

%files
%doc README.md
%license LICENSE
%{_bindir}/tailscale
%{_sbindir}/tailscaled
%{_unitdir}/tailscaled.service
%{_unitdir}/tailscale-online.target
%{_unitdir}/tailscale-wait-online.service
%config(noreplace) %{_sysconfdir}/default/tailscaled
%dir %attr(0700,root,root) %{_localstatedir}/lib/tailscale
%dir %attr(0750,root,root) %{_localstatedir}/cache/tailscale
%{_datadir}/bash-completion/completions/tailscale
%{_datadir}/fish/vendor_completions.d/tailscale.fish
%{_datadir}/zsh/site-functions/_tailscale

%files -n go-tailscale
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
