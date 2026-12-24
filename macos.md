# About this pack: macOS internals and security

A collection of openly licensed references. Each page is under the license of its source. Headings were moved, and pictures and page settings were removed. No source endorses this collection.

- XNU kernel: copyright Apple Inc.. Apple Public Source License 2.0, text below. From https://github.com/apple-oss-distributions/xnu (f6217f8, 2025-10-16), 30 pages.
- macOS Security Compliance Project: copyright NIST and contributors. CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. From https://github.com/usnistgov/macos_security (d7841bf, 2026-12-23), 356 pages.
- Santa: copyright North Pole Security and Google. Apache License 2.0, https://www.apache.org/licenses/LICENSE-2.0. From https://github.com/northpolesec/santa (b2ad022, 2026-12-21), 23 pages.
- macOS Security and Privacy Guide: copyright drduh. MIT, text below. From https://github.com/drduh/macos-security-and-privacy-guide (e9e7814, 2026-12-02), 1 pages.

## License texts

### XNU kernel

```text
APPLE PUBLIC SOURCE LICENSE
Version 2.0 - August 6, 2003

Please read this License carefully before downloading this software.
By downloading or using this software, you are agreeing to be bound by
the terms of this License. If you do not or cannot agree to the terms
of this License, please do not download or use the software.

1. General; Definitions. This License applies to any program or other
work which Apple Computer, Inc. ("Apple") makes publicly available and
which contains a notice placed by Apple identifying such program or
work as "Original Code" and stating that it is subject to the terms of
this Apple Public Source License version 2.0 ("License"). As used in
this License:

1.1 "Applicable Patent Rights" mean: (a) in the case where Apple is
the grantor of rights, (i) claims of patents that are now or hereafter
acquired, owned by or assigned to Apple and (ii) that cover subject
matter contained in the Original Code, but only to the extent
necessary to use, reproduce and/or distribute the Original Code
without infringement; and (b) in the case where You are the grantor of
rights, (i) claims of patents that are now or hereafter acquired,
owned by or assigned to You and (ii) that cover subject matter in Your
Modifications, taken alone or in combination with Original Code.

1.2 "Contributor" means any person or entity that creates or
contributes to the creation of Modifications.

1.3 "Covered Code" means the Original Code, Modifications, the
combination of Original Code and any Modifications, and/or any
respective portions thereof.

1.4 "Externally Deploy" means: (a) to sublicense, distribute or
otherwise make Covered Code available, directly or indirectly, to
anyone other than You; and/or (b) to use Covered Code, alone or as
part of a Larger Work, in any way to provide a service, including but
not limited to delivery of content, through electronic communication
with a client other than You.

1.5 "Larger Work" means a work which combines Covered Code or portions
thereof with code not governed by the terms of this License.

1.6 "Modifications" mean any addition to, deletion from, and/or change
to, the substance and/or structure of the Original Code, any previous
Modifications, the combination of Original Code and any previous
Modifications, and/or any respective portions thereof. When code is
released as a series of files, a Modification is: (a) any addition to
or deletion from the contents of a file containing Covered Code;
and/or (b) any new file or other representation of computer program
statements that contains any part of Covered Code.

1.7 "Original Code" means (a) the Source Code of a program or other
work as originally made available by Apple under this License,
including the Source Code of any updates or upgrades to such programs
or works made available by Apple under this License, and that has been
expressly identified by Apple as such in the header file(s) of such
work; and (b) the object code compiled from such Source Code and
originally made available by Apple under this License.

1.8 "Source Code" means the human readable form of a program or other
work that is suitable for making modifications to it, including all
modules it contains, plus any associated interface definition files,
scripts used to control compilation and installation of an executable
(object code).

1.9 "You" or "Your" means an individual or a legal entity exercising
rights under this License. For legal entities, "You" or "Your"
includes any entity which controls, is controlled by, or is under
common control with, You, where "control" means (a) the power, direct
or indirect, to cause the direction or management of such entity,
whether by contract or otherwise, or (b) ownership of fifty percent
(50%) or more of the outstanding shares or beneficial ownership of
such entity.

2. Permitted Uses; Conditions & Restrictions. Subject to the terms
and conditions of this License, Apple hereby grants You, effective on
the date You accept this License and download the Original Code, a
world-wide, royalty-free, non-exclusive license, to the extent of
Apple's Applicable Patent Rights and copyrights covering the Original
Code, to do the following:

2.1 Unmodified Code. You may use, reproduce, display, perform,
internally distribute within Your organization, and Externally Deploy
verbatim, unmodified copies of the Original Code, for commercial or
non-commercial purposes, provided that in each instance:

(a) You must retain and reproduce in all copies of Original Code the
copyright and other proprietary notices and disclaimers of Apple as
they appear in the Original Code, and keep intact all notices in the
Original Code that refer to this License; and

(b) You must include a copy of this License with every copy of Source
Code of Covered Code and documentation You distribute or Externally
Deploy, and You may not offer or impose any terms on such Source Code
that alter or restrict this License or the recipients' rights
hereunder, except as permitted under Section 6.

2.2 Modified Code. You may modify Covered Code and use, reproduce,
display, perform, internally distribute within Your organization, and
Externally Deploy Your Modifications and Covered Code, for commercial
or non-commercial purposes, provided that in each instance You also
meet all of these conditions:

(a) You must satisfy all the conditions of Section 2.1 with respect to
the Source Code of the Covered Code;

(b) You must duplicate, to the extent it does not already exist, the
notice in Exhibit A in each file of the Source Code of all Your
Modifications, and cause the modified files to carry prominent notices
stating that You changed the files and the date of any change; and

(c) If You Externally Deploy Your Modifications, You must make
Source Code of all Your Externally Deployed Modifications either
available to those to whom You have Externally Deployed Your
Modifications, or publicly available. Source Code of Your Externally
Deployed Modifications must be released under the terms set forth in
this License, including the license grants set forth in Section 3
below, for as long as you Externally Deploy the Covered Code or twelve
(12) months from the date of initial External Deployment, whichever is
longer. You should preferably distribute the Source Code of Your
Externally Deployed Modifications electronically (e.g. download from a
web site).

2.3 Distribution of Executable Versions. In addition, if You
Externally Deploy Covered Code (Original Code and/or Modifications) in
object code, executable form only, You must include a prominent
notice, in the code itself as well as in related documentation,
stating that Source Code of the Covered Code is available under the
terms of this License with information on how and where to obtain such
Source Code.

2.4 Third Party Rights. You expressly acknowledge and agree that
although Apple and each Contributor grants the licenses to their
respective portions of the Covered Code set forth herein, no
assurances are provided by Apple or any Contributor that the Covered
Code does not infringe the patent or other intellectual property
rights of any other entity. Apple and each Contributor disclaim any
liability to You for claims brought by any other entity based on
infringement of intellectual property rights or otherwise. As a
condition to exercising the rights and licenses granted hereunder, You
hereby assume sole responsibility to secure any other intellectual
property rights needed, if any. For example, if a third party patent
license is required to allow You to distribute the Covered Code, it is
Your responsibility to acquire that license before distributing the
Covered Code.

3. Your Grants. In consideration of, and as a condition to, the
licenses granted to You under this License, You hereby grant to any
person or entity receiving or distributing Covered Code under this
License a non-exclusive, royalty-free, perpetual, irrevocable license,
under Your Applicable Patent Rights and other intellectual property
rights (other than patent) owned or controlled by You, to use,
reproduce, display, perform, modify, sublicense, distribute and
Externally Deploy Your Modifications of the same scope and extent as
Apple's licenses under Sections 2.1 and 2.2 above.

4. Larger Works. You may create a Larger Work by combining Covered
Code with other code not governed by the terms of this License and
distribute the Larger Work as a single product. In each such instance,
You must make sure the requirements of this License are fulfilled for
the Covered Code or any portion thereof.

5. Limitations on Patent License. Except as expressly stated in
Section 2, no other patent rights, express or implied, are granted by
Apple herein. Modifications and/or Larger Works may require additional
patent licenses from Apple which Apple may grant in its sole
discretion.

6. Additional Terms. You may choose to offer, and to charge a fee for,
warranty, support, indemnity or liability obligations and/or other
rights consistent with the scope of the license granted herein
("Additional Terms") to one or more recipients of Covered Code.
However, You may do so only on Your own behalf and as Your sole
responsibility, and not on behalf of Apple or any Contributor. You
must obtain the recipient's agreement that any such Additional Terms
are offered by You alone, and You hereby agree to indemnify, defend
and hold Apple and every Contributor harmless for any liability
incurred by or claims asserted against Apple or such Contributor by
reason of any such Additional Terms.

7. Versions of the License. Apple may publish revised and/or new
versions of this License from time to time. Each version will be given
a distinguishing version number. Once Original Code has been published
under a particular version of this License, You may continue to use it
under the terms of that version. You may also choose to use such
Original Code under the terms of any subsequent version of this
License published by Apple. No one other than Apple has the right to
modify the terms applicable to Covered Code created under this
License.

8. NO WARRANTY OR SUPPORT. The Covered Code may contain in whole or in
part pre-release, untested, or not fully tested works. The Covered
Code may contain errors that could cause failures or loss of data, and
may be incomplete or contain inaccuracies. You expressly acknowledge
and agree that use of the Covered Code, or any portion thereof, is at
Your sole and entire risk. THE COVERED CODE IS PROVIDED "AS IS" AND
WITHOUT WARRANTY, UPGRADES OR SUPPORT OF ANY KIND AND APPLE AND
APPLE'S LICENSOR(S) (COLLECTIVELY REFERRED TO AS "APPLE" FOR THE
PURPOSES OF SECTIONS 8 AND 9) AND ALL CONTRIBUTORS EXPRESSLY DISCLAIM
ALL WARRANTIES AND/OR CONDITIONS, EXPRESS OR IMPLIED, INCLUDING, BUT
NOT LIMITED TO, THE IMPLIED WARRANTIES AND/OR CONDITIONS OF
MERCHANTABILITY, OF SATISFACTORY QUALITY, OF FITNESS FOR A PARTICULAR
PURPOSE, OF ACCURACY, OF QUIET ENJOYMENT, AND NONINFRINGEMENT OF THIRD
PARTY RIGHTS. APPLE AND EACH CONTRIBUTOR DOES NOT WARRANT AGAINST
INTERFERENCE WITH YOUR ENJOYMENT OF THE COVERED CODE, THAT THE
FUNCTIONS CONTAINED IN THE COVERED CODE WILL MEET YOUR REQUIREMENTS,
THAT THE OPERATION OF THE COVERED CODE WILL BE UNINTERRUPTED OR
ERROR-FREE, OR THAT DEFECTS IN THE COVERED CODE WILL BE CORRECTED. NO
ORAL OR WRITTEN INFORMATION OR ADVICE GIVEN BY APPLE, AN APPLE
AUTHORIZED REPRESENTATIVE OR ANY CONTRIBUTOR SHALL CREATE A WARRANTY.
You acknowledge that the Covered Code is not intended for use in the
operation of nuclear facilities, aircraft navigation, communication
systems, or air traffic control machines in which case the failure of
the Covered Code could lead to death, personal injury, or severe
physical or environmental damage.

9. LIMITATION OF LIABILITY. TO THE EXTENT NOT PROHIBITED BY LAW, IN NO
EVENT SHALL APPLE OR ANY CONTRIBUTOR BE LIABLE FOR ANY INCIDENTAL,
SPECIAL, INDIRECT OR CONSEQUENTIAL DAMAGES ARISING OUT OF OR RELATING
TO THIS LICENSE OR YOUR USE OR INABILITY TO USE THE COVERED CODE, OR
ANY PORTION THEREOF, WHETHER UNDER A THEORY OF CONTRACT, WARRANTY,
TORT (INCLUDING NEGLIGENCE), PRODUCTS LIABILITY OR OTHERWISE, EVEN IF
APPLE OR SUCH CONTRIBUTOR HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH
DAMAGES AND NOTWITHSTANDING THE FAILURE OF ESSENTIAL PURPOSE OF ANY
REMEDY. SOME JURISDICTIONS DO NOT ALLOW THE LIMITATION OF LIABILITY OF
INCIDENTAL OR CONSEQUENTIAL DAMAGES, SO THIS LIMITATION MAY NOT APPLY
TO YOU. In no event shall Apple's total liability to You for all
damages (other than as may be required by applicable law) under this
License exceed the amount of fifty dollars ($50.00).

10. Trademarks. This License does not grant any rights to use the
trademarks or trade names "Apple", "Apple Computer", "Mac", "Mac OS",
"QuickTime", "QuickTime Streaming Server" or any other trademarks,
service marks, logos or trade names belonging to Apple (collectively
"Apple Marks") or to any trademark, service mark, logo or trade name
belonging to any Contributor. You agree not to use any Apple Marks in
or as part of the name of products derived from the Original Code or
to endorse or promote products derived from the Original Code other
than as expressly permitted by and in strict compliance at all times
with Apple's third party trademark usage guidelines which are posted
at http://www.apple.com/legal/guidelinesfor3rdparties.html.

11. Ownership. Subject to the licenses granted under this License,
each Contributor retains all rights, title and interest in and to any
Modifications made by such Contributor. Apple retains all rights,
title and interest in and to the Original Code and any Modifications
made by or on behalf of Apple ("Apple Modifications"), and such Apple
Modifications will not be automatically subject to this License. Apple
may, at its sole discretion, choose to license such Apple
Modifications under this License, or on different terms from those
contained in this License or may choose not to license them at all.

12. Termination.

12.1 Termination. This License and the rights granted hereunder will
terminate:

(a) automatically without notice from Apple if You fail to comply with
any term(s) of this License and fail to cure such breach within 30
days of becoming aware of such breach;

(b) immediately in the event of the circumstances described in Section
13.5(b); or

(c) automatically without notice from Apple if You, at any time during
the term of this License, commence an action for patent infringement
against Apple; provided that Apple did not first commence
an action for patent infringement against You in that instance.

12.2 Effect of Termination. Upon termination, You agree to immediately
stop any further use, reproduction, modification, sublicensing and
distribution of the Covered Code. All sublicenses to the Covered Code
which have been properly granted prior to termination shall survive
any termination of this License. Provisions which, by their nature,
should remain in effect beyond the termination of this License shall
survive, including but not limited to Sections 3, 5, 8, 9, 10, 11,
12.2 and 13. No party will be liable to any other for compensation,
indemnity or damages of any sort solely as a result of terminating
this License in accordance with its terms, and termination of this
License will be without prejudice to any other right or remedy of
any party.

13. Miscellaneous.

13.1 Government End Users. The Covered Code is a "commercial item" as
defined in FAR 2.101. Government software and technical data rights in
the Covered Code include only those rights customarily provided to the
public as defined in this License. This customary commercial license
in technical data and software is provided in accordance with FAR
12.211 (Technical Data) and 12.212 (Computer Software) and, for
Department of Defense purchases, DFAR 252.227-7015 (Technical Data --
Commercial Items) and 227.7202-3 (Rights in Commercial Computer
Software or Computer Software Documentation). Accordingly, all U.S.
Government End Users acquire Covered Code with only those rights set
forth herein.

13.2 Relationship of Parties. This License will not be construed as
creating an agency, partnership, joint venture or any other form of
legal association between or among You, Apple or any Contributor, and
You will not represent to the contrary, whether expressly, by
implication, appearance or otherwise.

13.3 Independent Development. Nothing in this License will impair
Apple's right to acquire, license, develop, have others develop for
it, market and/or distribute technology or products that perform the
same or similar functions as, or otherwise compete with,
Modifications, Larger Works, technology or products that You may
develop, produce, market or distribute.

13.4 Waiver; Construction. Failure by Apple or any Contributor to
enforce any provision of this License will not be deemed a waiver of
future enforcement of that or any other provision. Any law or
regulation which provides that the language of a contract shall be
construed against the drafter will not apply to this License.

13.5 Severability. (a) If for any reason a court of competent
jurisdiction finds any provision of this License, or portion thereof,
to be unenforceable, that provision of the License will be enforced to
the maximum extent permissible so as to effect the economic benefits
and intent of the parties, and the remainder of this License will
continue in full force and effect. (b) Notwithstanding the foregoing,
if applicable law prohibits or restricts You from fully and/or
specifically complying with Sections 2 and/or 3 or prevents the
enforceability of either of those Sections, this License will
immediately terminate and You must immediately discontinue any use of
the Covered Code and destroy all copies of it that are in your
possession or control.

13.6 Dispute Resolution. Any litigation or other dispute resolution
between You and Apple relating to this License shall take place in the
Northern District of California, and You and Apple hereby consent to
the personal jurisdiction of, and venue in, the state and federal
courts within that District with respect to this License. The
application of the United Nations Convention on Contracts for the
International Sale of Goods is expressly excluded.

13.7 Entire Agreement; Governing Law. This License constitutes the
entire agreement between the parties with respect to the subject
matter hereof. This License shall be governed by the laws of the
United States and the State of California, except that body of
California law concerning conflicts of law.

Where You are located in the province of Quebec, Canada, the following
clause applies: The parties hereby confirm that they have requested
that this License and all related documents be drafted in English. Les
parties ont exige que le present contrat et tous les documents
connexes soient rediges en anglais.

EXHIBIT A.

"Portions Copyright (c) 1999-2003 Apple Computer, Inc. All Rights
Reserved.

This file contains Original Code and/or Modifications of Original Code
as defined in and that are subject to the Apple Public Source License
Version 2.0 (the 'License'). You may not use this file except in
compliance with the License. Please obtain a copy of the License at
http://www.opensource.apple.com/apsl/ and read it before using this
file.

The Original Code and all software distributed under the License are
distributed on an 'AS IS' basis, WITHOUT WARRANTY OF ANY KIND, EITHER
EXPRESS OR IMPLIED, AND APPLE HEREBY DISCLAIMS ALL SUCH WARRANTIES,
INCLUDING WITHOUT LIMITATION, ANY WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE, QUIET ENJOYMENT OR NON-INFRINGEMENT.
Please see the License for the specific language governing rights and
limitations under the License."
```

### macOS Security and Privacy Guide

```text
The MIT License (MIT)

Copyright (c) 2015

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

# XNU kernel: XNU Allocators best practices

The right way to allocate memory in the kernel.

### Introduction

XNU proposes two ways to allocate memory:

- the VM subsystem that provides allocations at the granularity of pages (with
  `kmem_alloc` and similar interfaces);
- the zone allocator subsystem (`<kern/zalloc.h>`) which is a slab-allocator of
  objects of fixed size.

In addition to that, `<kern/kalloc.h>` provides a variable-size general purpose
allocator implemented as a collection of zones of fixed size, and overflowing to
`kmem_alloc` for allocations larger than a few pages (32KB when this
document was being written but this is subject to change/tuning in the future).

The Core Kernel allocators rely on the following headers:

- `<kern/zalloc.h>` and `<kern/kalloc.h>` for its API surface, which most
  clients should find sufficient,
- `<kern/zalloc_internal.h>` for interfaces that need to be exported
  for introspection and implementation purposes, and is not meant
  for general consumption.

This document will present the best practices to allocate memory
in the kernel, from a security perspective.

### Permanent allocations

The kernel sometimes needs to provide persistent allocations that depend on
parameters that aren't compile time constants, but will not vary over time (NCPU
is an obvious example here).

The zone subsystem provides a `zalloc_permanent*` family of functions that help
allocating memory in such a fashion in a very compact way.

Unlike the typical zone allocators, this allows for arbitrary sizes, in a
similar fashion to `kalloc`. These functions will never fail (if the allocation
fails, the kernel will panic), and always return zeroed memory. Trying to free
these allocations results in a kernel panic.

### Allocation flags

Most `zalloc` or `kalloc` functions take `zalloc_flags_t` typed flags.
When flags are expected, exactly one of `Z_WAITOK`, `Z_NOWAIT` or `Z_NOPAGEWAIT`
is to be passed:

- `Z_WAITOK` means that the zone allocator can wait and block,
- `Z_NOWAIT` can be used to require a fully non blocking behavior, which can be
  used for allocations under spinlock and other preemption disabled contexts;
- `Z_NOPAGEWAIT` allows for the allocator to block (typically on mutexes),
  but not to wait for available pages if there are none, this is only useful
  for the buffer cache, and most client should either use `Z_NOWAIT` or `Z_WAITOK`.

Other important flags:

- `Z_ZERO` if zeroed memory is expected (nowadays most of the allocations will
  be zeroed regardless, but it's always clearer to specify it), note that it is
  often more efficient than calling bzero as the allocator tends to maintain
  freed memory as zeroed in the first place,
- `Z_NOFAIL` if the caller knows the allocation can't fail: allocations that are
   made with `Z_WAITOK` from regular (non exhaustible) zones, or from `kalloc*`
   interfaces with a size smaller than `KALLOC_SAFE_ALLOC_SIZE`,
  will never fail (the kernel will instead panic if no memory can be found).
  `Z_NOFAIL` can be used to denote that the caller knows about this.
  If `Z_NOFAIL` is incorrectly used, then the zone allocator will panic at runtime.

### Zones (zalloc)

The first blessed way to allocate memory in the kernel is by using zones.
Zones are mostly meant to be used in Core XNU and some "BSD" kexts.

It is generally recommended to create zones early and to store the `zone_t`
pointer in read-only memory (using `SECURITY_READ_ONLY_LATE` storage).

Zones are more feature-rich than `kalloc`, and some features can only be
used when making a zone:

- the object type being allocated requires extremely strong segregation
  from other types (typically `zone_require` will be used with this zone),
- the object type implements some form of security boundary and wants to adopt
  the read-only allocator (See `ZC_READONLY`),
- the allocation must be per-cpu,
- ...

In the vast majority of cases however, using `kalloc_type` (or `IOMallocType`)
is preferred.

### The Typed allocator

Ignoring VM allocations (or wrappers like `IOMemoryDescriptor`), the only
blessed way to allocate typed memory in XNU is using the typed allocator
`kalloc_type` or one of its variants (like IOKit's `IOMallocType`) and untyped
memory that doesn't contain pointers is using the data API `kalloc_data` or
one of its variants (like IOKit's `IOMallocData`). However, this comes with
additional requirements.

Note that at this time, those interfaces aren't exported to third parties,
as its ABI has not yet converged.

#### A word about types

The typed allocators assume that allocated types fit a very precise model.
If the allocations you perform do not fit the model, then your types
must be restructured to fit, for security reasons.

A general theme will be the separation of data/primitive types from pointers,
as attackers tend to use data/pointer overlaps to carry out their exploitations.

The typed allocators use compiler support to infer signatures
of the types being allocated. Because some scalars actually represent
kernel pointers (like `vm_offset_t`,`vm_address_t`, `uintptr_t`, ...),
types or structure members can be decorated with `__kernel_ptr_semantics`
to denote when a data-looking type is actually a pointer.

Do note that `__kernel_data_semantics` and `__kernel_dual_semantics`
are also provided but should typically rarely be used.

##### fixed-sized types

The first case is fixed size types, this is typically a `struct`, `union`
or C++ `class`. Fixed-size types must follow certain rules:

- types should be small enough to fit in the zone allocator:
  smaller than `KALLOC_SAFE_ALLOC_SIZE`. When this is not the case,
  we have typically found that there is a large array of data,
  or some buffer in that type, the solution is to outline this allocation.
  kernel extensions must define `KALLOC_TYPE_STRICT_SIZE_CHECK` to turn
  misuse of `kalloc_type()` relative to size at compile time, it's default in XNU.
- for union types, data/pointer overlaps should be avoided if possible.
  when this isn't possible, a zone should be considered.

##### Variable-sized types

These come in two variants: arrays, and arrays prefixed with a header.
Any other case must be reduced to those, by possibly making more allocations.

An array is simply an allocation of several fixed-size types,
and the rules of "fixed-sized types" above apply to them.

The following rules are expected when dealing with variable sized allocations:

- variable sized allocations should have a single owner and not be refcounted;
- under the header-prefixed form, if the header contains pointers,
  then the array element type **must not** be only data.

If those rules can't be followed, then the allocation must be split with
the header becoming a fixed-sized type becoming the single owner
of an array.

##### Untyped memory

When allocating untyped memory with the data APIs ensure that it doesn't
contain kernel pointers. If your untyped allocation contains kernel pointers
consider splitting the allocation into two: one part that is typed and contains
the kernel pointers and the second that is untyped and data-only.

#### API surface

<table>
  <tr>
    <th>Interface</th>
    <th>API</th>
    <th>Notes</th>
  </tr>
  <tr>
    <td>Data/Primitive types</td>
    <td>

      <b>Core Kernel</b>:
      <tt>kalloc_data(size, flags)</tt>
      <tt>krealloc_data(ptr, old_size, new_size, flags)</tt>
      <tt>kfree_data(ptr, size)</tt>
      <tt>kfree_data_counted_by(ptr_var, count_var)</tt>
      <tt>kfree_data_sized_by(ptr_var, byte_count_var)</tt>
      <tt>kfree_data_addr(ptr)</tt>

      <b>IOKit untyped variant (returns <tt>void *</tt>)</b>:
      <tt>IOMallocData(size)</tt>
      <tt>IOMallocZeroData(size)</tt>
      <tt>IOFreeData(ptr, size)</tt>

      <b>IOKit typed variant (returns <tt>type_t *</tt>)</b>:
      <tt>IONewData(type_t, count)</tt>
      <tt>IONewZeroData(type_t, count)</tt>
      <tt>IODeleteData(ptr, type_t, count)</tt>

    </td>
    <td>This should be used when the allocated type contains no kernel pointer only</td>
  </tr>
  <tr>
    <td>Fixed-sized type</td>
    <td>

      <b>Core Kernel</b>:
      <tt>kalloc_type(type_t, flags)</tt>
      <tt>kfree_type(type_t, ptr)</tt>

      <b>IOKit:</b>
      <tt>IOMallocType(type_t)</tt>
      <tt>IOFreeType(ptr, type_t)</tt>

    </td>
    <td>

      Note that this is absolutely OK to use this variant
      for data/primitive types, it will be redirected to <tt>kalloc_data</tt>
      (or <tt>IOMallocData</tt>).

    </td>
  </tr>
  <tr>
    <td>Arrays of fixed-sized type</td>
    <td>

      <b>Core Kernel</b>:
      <tt>kalloc_type(type_t, count, flags)</tt>
      <tt>kfree_type(type_t, count, ptr)</tt>

      <b>IOKit:</b>
      <tt>IONew(type_t, count)</tt>
      <tt>IONewZero(type_t, count)</tt>
      <tt>IODelete(ptr, type_t, count)</tt>

    </td>
    <td>

      <tt>kalloc_type(type_t, ...)</tt> (resp. <tt>IONew(type_t, 1)</tt>)
      <b>isn't</b> equivalent to <tt>kalloc_type(type_t, 1, ...)</tt>
      (resp. <tt>IOMallocType(type_t)</tt>). Mix-and-matching interfaces
      will result in panics.

      Note that this is absolutely OK to use this variant
      for data/primitive types, it will be redirected to <tt>kalloc_data</tt>.

    </td>
  </tr>
  <tr>
    <td>Header-prefixed arrays of fixed-sized type</td>
    <td>

      <b>Core Kernel</b>:
      <tt>kalloc_type(hdr_type_t, type_t, count, flags)</tt>
      <tt>kfree_type(hdr_type_t, type_t, count, ptr)</tt>

      <b>IOKit:</b>
      <tt>IONew(hdr_type_t, type_t, count)</tt>
      <tt>IONewZero(hdr_type_t, type_t, count)</tt>
      <tt>IODelete(ptr, hdr_type_t, type_t, count)</tt>

    </td>
    <td>

      <tt>hdr_type_t</tt> can't contain a refcount,
      and <tt>type_t</tt> can't be a primitive type.

    </td>
  </tr>
</table>

`kfree_data_counted_by` and `kfree_data_sized_by` are used when working with
-fbounds-safety and pointers with __counted_by and __sized_by modifiers,
respectively. They expect both their pointer and size arguments to be
modifiable, and the pointer and size will be set to 0 together, in accordance
with -fbounds-safety semantics. Please note that arguments are evaluated
multiple times. When -fbounds-safety is enabled, the compiler can help ensuring
correct usage of these macros; with -fbounds-safety disabled, engineers are on
their own to ensure proper usage.

### C++ classes and operator new.

This section covers how typed allocators should be adopted to use
`operator new/delete` in C++. For C++ classes, the approach required
differs based on whether the class inherits from `OSObject` or not.

Most, if not all, C++ objects used in conjuction with IOKit APIs
should probably use OSObject as a base class. C++ operators
and non-POD types should be used seldomly.

#### OSObject subclasses

All subclasses of `OSObject` must declare and define one of IOKit's
`OSDeclare*` and `OSDefine*` macros. As part of those, an `operator new` and
`operator delete` are injected that force objects to enroll into `kalloc_type`.

Note that idiomatic IOKit is supposed to use `OSTypeAlloc(Class)`.

#### Other classes

Unlike `OSObject` subclasses, regular C++ classes must adopt typed allocators
manually. If your struct or class is POD (Plain Old Data), then replacing usage of
`new/delete` (resp. `new[]/delete[]`) with `IOMallocType/IOFreeType` (resp.
`IONew/IODelete`) is safe.

However, if you have non default structors, or members of your class/struct
have non default structors, you will need to manually enroll it into `kalloc_type`.
This can be accomplished through one of the following approaches, and it lets you
to continue to use C++'s new and delete keywords to allocate/deallocate instances.

The first approach is to subclass the IOTypedOperatorsMixin struct. This will
adopt typed allocators for your class/struct by providing the appropriate
implementations for `operator new/delete`:

```cpp
struct Type : public IOTypedOperatorsMixin<Type> {
    ...
};
```

Alternatively, if you cannot use the mixin approach, you can use the
`IOOverrideTypedOperators` macro to override `operator new/delete`
within your class/struct declaration:

```cpp
struct Type {
    IOOverrideTypedOperators(Type);
    ...
};
```

Finally, if you need to decouple the declaration of the operators from
their implementation, you can use `IODeclareTypedOperators` paired with
`IODefineTypedOperators`, to declare the operators within your class/struct
declaration and then provide their definition out of line:

```cpp
// declaration
struct Type {
    IODeclareTypedOperators(Type);
    ...
};

// definition
IODefineTypedOperators(Type)
```

When a class/struct adopts typed allocators through one of those approaches,
all its subclasses must also explicitly adopt typed allocators. It is not
sufficient for a common parent within the class hierarchy to enroll, in order to
automatically provide the implementation of the operators for all of its children:
each and every subclass in the class hierarchy must also explicitly do the same.

#### The case of operator new[]

The ABI of `operator new[]` is unfortunate, as it denormalizes
data that we prefer to be known by the owning object
(the element sizes and array element count).

It also makes those allocations ripe for abuse in an adversarial
context as this denormalized information is at the begining
of the structure, making it relatively easy to attack with
out-of-bounds bugs.

For this reason, the default variants of the mixin and the macros
presented above will delete the implementation of `operator new[]`
from the class they are applied to.

However, if those must be used, you can add adopt the typed
allocators on your class by using the appropriate variant
which explicitly implements the support for array operators:
- `IOTypedOperatorsMixinSupportingArrayOperators`
- `IOOverrideTypedOperatorsSupportingArrayOperators`
- `IO{Declare, Define}TypedOperatorsSupportingArrayOperators`

#### Scalar types

The only accepted ways of using `operator new/delete` and their variants are the ones
described above. You should never use the operators on scalar types. Instead, you
should use the appropriate typed allocator API based on the semantics of the memory
being allocated (i.e. `IOMallocData` for data only buffers, and `IOMallocType`/`IONew`
for any other type).

#### Wrapping C++ type allocation in container OSObjects

The blessed way of wrapping and passing a C++ type allocation for use in the
libkern collection is using `OSValueObject`. Please do not use `OSData` for this
purpose as its backing store should not contain kernel pointers.

`OSValueObject<T>` allows you to safely use an `OSData` like API surface
wrapping a structure of type `T`. For each unique `T` being used, the
`OSValueObject<T>` must be instantiated in a module of your kernel extension,
using `OSDefineValueObjectForDependentType(T);`.

# XNU kernel: The Read-Only Allocator

Allocating read-only data in xnu.

### Introduction

The Read-Only Allocator is an extension of the zone allocator that facilitates
"read-only" allocations.  Data allocated from a read-only zone can only be
modified programmatically through the `zalloc_ro_mut` function.

Read-only zones are intended for very specific use cases where the data being
managed directly affects runtime security decisions.

### Discussion

The purpose of the Read-Only Allocator is to protect security-
sensitive data from being targeted by memory corruption vulnerabilities.

While, historically, the modus operandi for an advanced attacker is to seize
control of kernel execution, advances in control flow integrity defenses, such
as PAC, means that today's attacker favors data-only attacks to achieve
compromise.  Typically this involves using a controlled write primitive to
target data structures in the kernel's memory that effectively disables or
bypasses obstacles standing in the way of the desired data.

By necessity, we store lots of data on the heap that informs the various
security mechanisms on our platforms.  The heap traditionally dispenses
directly mutable allocations because this fits what we need the memory for:
frequent, fast and easy read/write access to memory.  Unfortunately, these are
also the requirements for an attacker looking to exploit a controllable write
into kernel memory.

For globals, `SECURITY_READ_ONLY_(EARLY|LATE)` provides an elegant protection
mechanism, but unfortunately that doesn't cater for dynamic runtime
allocations.

This is where the Read-Only Allocator provides its defense: we observe that
the majority of security-sensitive data that we allocate on the heap tends to
be written into memory once and seldom changed thereafter.  We can therefore
trade some of this ease of access in exchange for stronger guarantees on the
integrity of the data.

Data under the control of the Read-Only Allocator can be read from just as
cheaply and easily as other data, but writing to it must be done through the
relatively expensive `zalloc_ro_mut` function.  By insisting that data be
written programmatically (i.e. through calling a function), we raise the cost
of targeting that data towards the cost of seizing control of kernel
execution.

### Data Structure Strategies

To make best use of the Read-Only Allocator, some simple advice should be
followed:

1. Pointers to read-only elements should either reside in read-only memory
   themselves, or be protected by PAC.
2. Where there is a 1:1 mapping between read/write and read-only elements, the
   read-only element should include a pointer back to the read/write side (a
   "back reference") that is validated when traversing from read/write to
   read-only.

On Point 1: data structures are typically stored through chains of pointers --
e.g. a thread points to its task, which points to its proc, which points to
its credential.  The principle here is to ensure the integrity of the entire
chain from source pointer (e.g. thread) to destination data (e.g. credential).

On Point 2: by storing a back reference on the read-only side of 1:1
relationships, we can validate the ownership invariant that we expect to hold.
If this is violated, it suggests that a use-after-free has happened -- perhaps
through a genuine bug, or perhaps by an attacker targeting the zone allocator
itself.

### Should I Use the Read-Only Allocator?

The Read-Only Allocator is intended to protect data from very specific
threats.  This means that for most data, it simply doesn't make sense to use
it.  Its use is primarily geared toward allocations supporting security
boundaries such as labels, sandboxing, audit tokens, etc.

### API

Read-only zones cannot be created after lockdown.  To create a new read-only
zone, a new identifier must be added to the `zone_reserved_id_t` enumeration
and it must be created by passing `ZC_READONLY` through either `ZONE_INIT` or
`zone_create_ext`.

We require identifiers for read-only zones for two reasons: firstly to ensure
that we're making conscious, considered choices over which zones are made
read-only, and secondly to allow for more stringent validation at the API
boundary.

Once a read-only zone is created, the API for using it is small and simple.
The key functions are:

- `zalloc_ro`: Allocate an element from a read-only zone.
- `zfree_ro`: Free an element back to a read-only zone.  Note that this is a
  macro that automatically zeroes the pointer after freeing.
- `zone_require_ro`: Verify that an element belongs to a given read-only zone
  and panic if it doesn't.
- `zalloc_ro_mut`: Modify part of an element allocated from a read-only zone.
  Think of this as a special `memcpy` to write into your elements.
- `zalloc_ro_update_elem`: A convenience function for calling `zalloc_ro_mut`
  over the entirety of an element: simply passes an offset of zero and size
  equal to the size of the elements in the zone.

Note that `zfree_ro`, `zalloc_ro_mut` and `zalloc_ro_update_elem` will
perform a `zone_require_ro` on the element themselves; there's no need to do
this manually beforehand.

# XNU kernel: EL0-accessible state

ARM Scalable Matrix Extension
=============================

Managing hardware resources related to SME state.

Introduction
------------

This document describes how xnu manages the hardware resources associated with
ARM's Scalable Matrix Extension (SME).

SME is an ARMv9 extension intended to accelerate matrix math operations.  SME
builds on top of ARM's previous Scalable Vector Extension (SVE), which extends
the length of the FPSIMD register files and adds new 1D vector-math
instructions.  SME extends SVE by adding a matrix register file and associated
2D matrix-math instructions.  SME2 further extends SME with additional
instructions and register state.

This document summarizes SVE, SME, and SME2 hardware features that are relevant
to xnu.  It is not intended as a full programming guide for SVE or SME: readers
may find a full description of these ISAs in the
[SVE supplement to the ARM ARM](https://developer.arm.com/documentation/ddi0584/latest/)
and [SME supplement to the ARM ARM](https://developer.arm.com/documentation/ddi0616/latest/),
respectively.

Hardware overview
-----------------

SVE, SME, and SME2 introduce four new EL0-accessible register
files 1 :

- vector registers `Z0`-`Z31`
- predicate registers `P0`-`P15`
- matrix data `ZA` (SME/SME2 only)
- look-up table `ZT0` (SME2 only)

These register files are unbanked, i.e., their contents are shared across all
exception levels.  Data can be copied between these registers and system memory
using specialized `ldr` and `str` variants.  SME also adds `mov` variants that
can directly copy data between the vector and matrix register files.

Most of these register files supplement, rather than replace, the existing ARM
register files.  However the `Z` register file effectively extends the length of
the existing FPSIMD `V` register file.  Instructions targeting the `V` register
file will now access the lower 128 bits of the corresponding `Z` register.

The size of most of these files is defined by the *streaming vector length*
(SVL), a power-of-two between 128 and 2048 inclusive.  Each `Z` register is SVL
bits in size; each `P` register is SVL / 8 bits in size; and `ZA` is SVL x SVL
bits in size.  The value of SVL is determined by both hardware and software.
Hardware places an implementation-defined cap on SVL, and privileged software
can further reduce SVL for itself and lower exception levels.

In contrast, `ZT0` is fixed at 512 bits, independent of SVL.

SME also adds a single EL0-accessible system register `TPIDR2_EL0`.  Like
`TPIDR_EL0`, `TPIDR2_EL0` is officially reserved for ABI use, but its contents
have no particular meaning to hardware.

#### PSTATE changes

SME adds two orthogonal states to `PSTATE`.

`PSTATE.SM` moves the CPU in and out of a special execution mode called
*streaming SVE mode*.  Software must enter streaming SVE mode to execute most
SME instructions.  However software must then exit streaming SVE mode to execute
many legacy SIMD instructions 2 .  To make
things even more complicated, these transitions cause the CPU to zero out the
`V`/`Z` and `P` register files, and to set all `FPSR` flags.  When software
needs to retain this state across `PSTATE.SM` transitions, it must manually
stash the state in memory.

`PSTATE.ZA` independently controls whether the contents of `ZA` and `ZT0` are
valid.  Setting `PSTATE.ZA` zeroes out both register files, and enables
instructions that access them.  Clearing `PSTATE.ZA` causes `ZA` and `ZT0`
accesses to trap.

Most SME instructions require both `PSTATE.SM` and `PSTATE.ZA` to be
set, so software usually toggles both bits at the same time.  However setting
these bits independently can be useful when software needs to interleave SME and
FPSIMD instructions.  If software needs to temporarily exit streaming SVE mode
to execute FPSIMD instructions, setting `PSTATE.{SM,ZA} = {0,1}` will do so
without clobbering the `ZA` or `ZT0` array.

`PSTATE.{SM,ZA} = {0,0}` acts as a hint to the CPU that it may power down
SME-related hardware.  Hence software should clear these bits as soon as
SME state can be discarded.

These `PSTATE` bits are accessible to software in several ways:

- Reads or writes to the `SVCR` system register, which packs both bits into
  a single register
- Writes to the `SVCRSM`, `SVCRZA`, or `SVCRSMZA` system registers with the
  immediate values `0` or `1`, which directly modify the specified bit(s)
- `sm{start,stop} (sm|za)` pseudo-instructions, which are assembler aliases for
  the above `msr` instructions

Regardless of which method is used to access these bits, software generally does
not need explicit barriers.  Specifically, ARM guarantees that all direct and
indirect reads from these bits will appear in program order relative to any
direct writes.

#### Other hardware resources

An implementation may share SME compute resources across multiple CPUs.  In this
case, the per-CPU `SMPRI_EL1` controls the relative priority of the SME
instructions issued by that CPU.  ARM guarantees that higher `SMPRI_EL1` values
indicate higher priorities, and that setting `SMPRI_EL1 = 0` on all CPUs is a
safe way to disable SME prioritization.  Otherwise the exact meaning of
`SMPRI_EL1` is implementation-defined.

EL2 may trap guest reads and writes to `SMPRI_EL1` using the fine-grained trap
controls `HFGRTR_EL2.nSMPRI_EL1` and `HFGWTR_EL2.nSMPRI_EL1`, respectively.
Alternatively, EL2 may adjust the effective SME priority at EL0 and EL1 without
trapping, by populating the lookup table register `SMPRIMAP_EL2` and setting the
control bit `HCRX_EL2.SMPME`.  When `HCRX_EL2.SMPME` is set, SME instructions
executed at EL0 and EL1 will interpret `SMPRI_EL1` as an index into
`SMPRIMAP_EL2` rather than as a raw priority value.

`SMIDR_EL1` advertises hardware properties about the SME implementation,
including whether SME execution priority is implemented.

`CPACR_EL1` and `CPTR_ELx` have controls that can trap SVE and SME operations.
Two of these are relevant to Apple's SME
implementation 3 :

- `SMEN`: trap SME instructions and register accesses, including SVE
  instructions executed during streaming SVE mode.
- `FPEN`: trap FPSIMD, SME, and SVE instructions and most register accesses, but
  *not* `SVCR` accesses.  Lower priority than `SMEN`.

Several SME registers aren't affected by these controls, since they have their
own trapping mechanisms.  `SMPRI_EL1` has fine-grained hypervisor trap controls
as described above.  `SMIDR_EL1` accesses can trap to the hypervisor using the
existing `HCR_EL2.TID1` control bit.  Finally `TPIDR2_EL0` has a dedicated
control bit `SCTLR_ELx.EnTP2` along with fine-grained trap controls
`HFG{R,W}TR_EL2.TPIDR2_EL0`.

Software usage
--------------

#### SME PSTATE management

xnu has in-kernel SIMD instructions 4  which
become illegal while the CPU is in streaming SVE mode.  This poses a problem if
xnu interrupts EL0 while it is in the middle of executing SME-accelerated code.

Hence, anytime xnu enters the kernel with `PSTATE.SM` set, it saves the current
`Z`, `P`, and `SVCR` values and then clears `PSTATE.SM`.  xnu later restores
these values during kernel exit.  These operations occur in an assembly-only
module (`locore.s`) where we have strict control over code generation, and can
guarantee that no problematic SIMD instructions are executed while `PSTATE.SM`
is set.

Since the kernel may interrupt *itself*, kernel code is forbidden from entering
streaming SVE mode.  This policy means that xnu does not need to preserve
`TPIDR2_EL0`, `ZA`, or `ZT0` during kernel entry and exit, since there are no
in-kernel SME operations that could clobber them.

#### Context switching

xnu saves and restores `TPIDR2_EL0`, `ZA`, and `ZT0` inside the ARM64
implementation of `machine_switch_context()`, specifically as the routines
`machine_{save,restore}_sme_context()` in `osfmk/arm64/pcb.c`.  These in turn
build on lower-level routines to save and load SME register state, located in
`osfmk/arm64/sme.c`.  The low-level routines are built on top of the SME `str`
and `ldr` instructions, which can be executed outside of streaming SVE mode.

`machine_{save,restore}_sme_context()` unconditionally save and restore
`TPIDR2_EL0`, since its contents are valid even when EL0 isn't actually using
SME.  However `ZA`'s and `ZT0`'s contents are often invalid and hence do not
require context-switching.  `machine_save_sme_context()` reads `SVCR.ZA`
to determine if the `ZA` and `ZT0` arrays were actually valid at context-switch
time.  If not, it skips saving the invalid `ZA` and `ZT0` contents.

Likewise, when context-switching back to a thread where the saved-state
`SVCR.ZA` is cleared, `machine_restore_sme_context()` simply ensures that the
CPU's `PSTATE.ZA` bit is cleared (executing `smstop za` if necessary).  xnu does
not need to manually invalidate any `ZA` or `ZT0` state left by a previous
thread: the next time `PSTATE.ZA` is enabled, the CPU is architecturally
guaranteed to zero out both register files.

As noted above, xnu saves `SVCR` on kernel entry and uses it to restore
`PSTATE.SM` on kernel exit.  Hence `machine_restore_sme_context()` updates
`PSTATE.ZA` to match the new process's saved state, but doesn't update
`PSTATE.SM`.  Likewise `machine_restore_sme_context()` doesn't manipulate the `Z`
or `P` register files, since these will be updated on kernel exit.

Since SME thread state (`thread->machine.usme`) is large, and won't be used by
most threads, xnu lazily allocates the backing memory the first time a thread
encounters an SME instruction.  This is implemented by clearing `SCTLR_EL1.SMEN`
inside `machine_restore_sme_context()`, then performing the allocation during
the subsequent SME trap.

#### Execution priority

xnu does not currently have an API for changing SME execution priority.
Accordingly xnu resets `SMPRI_EL1` to `0` during CPU initialization, and
otherwise does not modify it at runtime.

#### Power management

xnu updates `PSTATE.ZA` during `machine_switch_sme_context()` using the `SVCR`
value stashed in the new thread's SME state.  If the new process has never used
SME, and hence doesn't have saved `ZA` state, xnu unconditionally clears
`PSTATE.ZA`.  This policy means that xnu issues the power-down hint
`PSTATE.{SM,ZA} = {0,0}` on every context-switch, unless the new thread has live
`ZA` state.  (Recall that `PSTATE.SM` was previously cleared on kernel entry.)

By extension, xnu will always issue this hint before entering WFI.  In order to
reach `arm64_retention_wfi()`, xnu must first context-switch to the idle thread,
which never has `ZA` state.

#### Virtualizing SME

SME introduces a number of new registers that the hypervisor needs to manage.
`SMCR_ELx` is the only one of these that's banked between EL1 and EL2.  The
`SVCR`, `SMPRI_EL1`, and `TPIDR2_EL0` system registers are all shared between
the host and guest, and must be managed by the host hypervisor accordingly.

More critically, the `Z`, `P`, `ZA`, and `ZT0` register files are also shared
across all exception levels.  To minimize the cost of managing this unbanked SME
register state, xnu tries to keep the guest matrix state resident in the CPU as
long as possible, even when the guest traps to EL2.  xnu will only spill the `ZA`
and `ZT0` state back to memory when one of two things happens:

(1) The `hv_vcpu_run` trap handler returns control all the way back to the VMM
    thread at host EL0

(2) xnu needs to context-switch the host VMM thread that owns the vCPU

In these cases xnu will spill the guest `ZA` and `ZT0` state back to memory,
then replace them with the VMM thread's or new thread's state (respectively).

Unfortunately since xnu has to disable streaming SVE mode to handle traps, it's
still forced to spill `Z` and `P` state to memory anytime the guest traps to EL2
with `PSTATE.SM` set.

Since xnu doesn't currently support SME prioritization, it sets `HCRX_EL2.SMPME`
and populates all `SMPRIMAP_EL2` entries with a value of `0`.  Guest OSes are
still allowed to write to `SMPRI_EL1`, but currently this has no effect on
the actual hardware priority.

Appendix: Mach thread-state APIs
--------------------------------

Low-level tools (e.g., debuggers) may access thread SVE and SME state through
the standard Mach APIs `thread_{get,set}_state`.  But because SVE and SME
register state are large and have implementation-defined size, accessing this
state can be more complicated than other thread state flavors.

xnu splits the SVE and SME thread state into several flavors:

| Flavor                                       | C thread-state type   | Description               |
|----------------------------------------------|-----------------------|---------------------------|
| `ARM_SME_STATE`                              | `arm_sme_state_t`     | SVCR, TPIDR2_EL0, and SVL |
| `ARM_SVE_Z_STATE1`, `ARM_SME_Z_STATE2`       | `arm_sve_z_state_t`   | Z register file           |
| `ARM_SVE_P_STATE`                            | `arm_sve_p_state_t`   | P register file           |
| `ARM_SME_ZA_STATE1` ... `ARM_SME_ZA_STATE16` | `arm_sme_za_state_t`  | ZA register file          |
| `ARM_SME2_STATE`                             | `arm_sme2_state_t`    | ZT0 register file         |

`arm_sve_z_state_t`, `arm_sve_p_state_t`, and `arm_sme_za_state_t` are
statically sized for a vector length of 2048 bits, the largest vector length
allowed by the ARM architecture.  In practice, all Apple CPUs currently use a
smaller vector length.  In this case `thread_get_state` will pad the unused
upper bits of each `z`, `p`, and `za` field with zeroes.  Likewise,
`thread_set_state` will ignore any unused upper bits.

`Z` can architecturally be up to 8 kilobytes in size.  Since this is too large
to fit in a single Mach message, xnu's Mach thread-state APIs divide the `Z`
register space into two different thread-state flavors.  Thread-state flavor
`ARM_SME_ZA_STATE1` accesses Z0-Z15, and thread-state flavor `ARM_SME_ZA_STATE2`
accesses Z16-Z31.

xnu likewise divides `ZA` into 4-kilobyte windows.  Thread-state flavor
`ARM_SME_ZA_STATE1` accesses the first 4 kilobytes of ZA space,
`ARM_SME_ZA_STATE2` accesses the next 4 kilobytes of ZA space, and so on up to
`ARM_SME_ZA_STATE16`.  When `ZA` is smaller than 4 kilobytes, `thread_get_state`
will pad the unused upper bytes of `arm_sme_za_state_t::za` with zeroes, and
`thread_set_state` will ignore any unused upper bytes.

`thread_{get,set}_state` will return `KERN_INVALID_ARGUMENT` if software tries
to do any of the following:

* Access SME or SME2 state on a CPU that doesn't implement FEAT_SME or FEAT_SME2
  (respectively)
* Access `Z` or `P` state when the target thread's `SVCR.SM` bit is cleared
* Access `ZA` or `ZT0` state when the target thread's `SVCR.ZA` bit is cleared
* Change the current `svl` value while setting `ARM_SME_STATE`

xnu does not currently support sending SME or SVE thread state with Mach
exception messages.  Mach APIs that set exception ports, such as
`thread_set_exception_ports`, will return `KERN_INVALID_ARGUMENT` if the
requested `flavor` is one of the values described in this appendix.

#### Sample code

The following C code illustrates how to interpret SME and SME2 state returned by
`thread_get_state`.  (To keep the code as simple as possible, it ignores all of
the possible error cases listed above.)

```c
arm_sme_state_t sme_state; mach_msg_type_number_t sme_state_count = ARM_SME_STATE_COUNT;
// Read SVL_B and SVCR
thread_get_state(thread, ARM_SME_STATE, &sme_state, &sme_state_count);

const uint64_t SVCR_SM = (1 << 0);
// Are Z and P valid?
if (sme_state.__svcr & SVCR_SM) {
    size_t z_element_size = sme_state.__svl_b;
    char z[32][z_element_size];
    size_t p_element_size = sme_state.__svl_b / 8;
    char p[16][p_element_size];

    arm_sve_z_state_t z_state; mach_msg_type_number_t z_state_count = ARM_SVE_Z_STATE_COUNT;
    // Read Z0-Z15 and copy active bits
    thread_get_state(thread, ARM_SVE_Z_STATE1, &z_state, &z_state_count);
    for (int i = 0; i < 16; i++) {
       memcpy(z[i], z_state.__z[i], z_element_size);
    }
    // Read Z16-Z32 and copy active bits
    thread_get_state(thread, ARM_SVE_Z_STATE2, &z_state, &z_state_count);
    for (int i = 0; i < 16; i++) {
       memcpy(z[i + 16], z_state.__z[i], z_element_size);
    }

    arm_sve_p_state_t p_state; mach_msg_type_number_t p_state_count = ARM_SVE_P_STATE_COUNT;
    // Read P0-P15 and copy active bits
    thread_get_state(thread, ARM_SVE_P_STATE, &p_state, &p_state_count);
    for (int i = 0; i < 16; i++) {
       memcpy(p[i], p_state.__p[i], p_element_size);
    }
}

const uint64_t SVCR_ZA = (1 << 1);
// Are ZA and ZT0 valid?
if (sme_state.__svcr & SVCR_ZA) {
    size_t za_size = sme_state.__svl_b * sme_state.__svl_b;
    char za[za_size];
    const size_t zt0_size = 64;
    char zt0[zt0_size];

    const size_t max_chunk_size = 4096;
    int n_chunks; size_t chunk_size;
    if (za_size <= max_chunk_size) {
        n_chunks = 1;
        chunk_size = za_size;
    } else {
        n_chunks = za_size / max_chunk_size;
        chunk_size = max_chunk_size;
    }

    for (int i = 0; i < n_chunks; i++) {
        arm_sme_za_state_t za_state; mach_msg_type_number_t za_state_count = ARM_SME_ZA_STATE_COUNT;
        // Read next chunk of ZA
        thread_get_state(thread, ARM_SME_ZA_STATE1 + i, &za_state, &za_state_count);
        memcpy(&za[chunk_size * i], za_state.__za, chunk_size);
    }

    arm_sme2_state_t sme2_state; mach_msg_type_number_t sme2_state_count = ARM_SME2_STATE;
    thread_get_state(thread, ARM_SME2_STATE, &sme2_state, &sme2_state_count);
    memcpy(zt0, sme2_state.__zt0, zt0_size);
}
```

Footnotes
---------

  1. For simplicity, this section describes the
behavior on Apple CPUs.  Details like register length and accessibility may
depend on whether the CPU is in streaming SVE mode (described later in the
document).  Apple's current SME implementation simply makes SVE features
inaccessible outside this mode.

  2. The optional CPU feature FEAT_SME_FA64
allows full use of the SIMD instruction set inside streaming SVE mode.
However xnu does not currently support any CPUs which implement FEAT_SME_FA64.

  3. `CPACR_EL1` and `CPTR_ELx` also have a
discrete trap control `ZEN` for SVE instruction and register accesses performed
outside streaming SVE mode.  This trap control isn't currently relevant to Apple
CPUs, since Apple's current SME implementation only allows SVE accesses inside
streaming SVE mode.

  4. LLVM is surprisingly aggressive about
emitting SIMD instructions unless explicitly inhibited by compiler flags.  Even
if the xnu build started inhibiting these instructions for targets that support
SME, they could still appear in existing kext binaries.

# XNU kernel: Bounds checking

The goal of -fbounds-safety is to prevent buffer overflows from escalating into
security issues. However, that escalation is prevented by crashing the program,
which, in the case of the kernel, means panicking the system. While panicking
is a lesser evil than allowing an attacker to compromise the system, it is
still a drastic measure.

xnu's build system supports several options controlling the enforcement of
bounds checks via clang's -fbounds-safety extension. This document describes a
process that implements our best practices to adopt -fbounds-safety in existing
code.

## Controllable aspects of -fbounds-safety

-fbounds-safety is enabled at a file granularity in the xnu build system.
Whether a given file builds with -fbounds-safety is controlled by the build
system's configuration `files` under each kernel component. For instance, one of
the first components in xnu to enable -fbounds-safety is bsd/net: as a result,
bsd/conf/files is where build system modifications were made.

There are five options that control aspects related to -fbounds-safety:

* whether -fbounds-safety is enabled at all;
* when it is disabled, whether we should allow `__indexable` and
  `__bidi_indexable` in source (or emit a compile-time error if they're used);
* when it is enabled, whether a trap should be a panic, or whether it should
  only report a telemetry event;
* when it is set to panic, whether we should optimize for code size at the
  expense of the quality of debug information.
* which set of new bounds checks (`-fbounds-safety-bringup-missing-checks`) are enabled

### Code size tradeoffs

We can ask clang to give us one trap instruction per function, which can have
significant positive effects on code size and performance. However, every bounds
check in that function will jump to that trap instruction when they fail. Debug
information on the trap instruction will be meaningless and the debugger won't
know where we came from. This manifests as a "function(), file.c:0" call stack
entry in the backtrace.

On the other hand, we can ask clang to give us one trap instruction per bounds
check. In that configuration, we get arguably bad codegen, but the backtrace is
always immediately readable and the trap location shows correctly in the
debugger.

To debug a panic in a build optimizing for code size, we can read disassembly
and make inferences based on register values. For instance, if we look at one
bounds check failing if register `x8` is greater than register `x9`, and in the
context of our panic we know that `x8` is 0x0 and `x9` is 0x1000, then we know
we can't possibly have failed because of that bounds check. There are scripts
to automate this reasoning–ask the -fbounds-safety DRIs for help if you run into
this situation.

### Bounds checking adoption level options

* (nothing): -fbounds-safety is disabled; it is an error to use `__indexable`
  and `__bidi_indexable` in source.
* `bound-checks-pending`: -fbounds-safety is disabled, but `__indexable` and
  `__bidi_indexable` are defined to nothing instead of causing compile-time
  errors.
* `bound-checks`: -fbounds-safety is enabled; failing bounds checks panic;
  optimize for code size at the detriment of debuggability.
* `bound-checks-debug`: -fbounds-safety is enabled; failing bounds checks panic;
  optimize for debug information at the detriment of efficient code.
* `bound-checks-soft`: -fbounds-safety is disabled for RELEASE kernels;
  for all other kernel configurations failing bounds checks generate a telemetry event
  instead of panicking; optimize for debug information at the detriment of efficient code.
* `bound-checks-seed`: -fbounds-safety is enabled. For RELEASE kernels, failing checks
  generate a telemetry event instead of panicking; for all other kernel configurations
  failing bound checks panic.

These options are mutually exclusive.

#### Bounds checking adoption level modifier options

In addition to the bounds checking adoption level options (e.g.
`bounds-checks-debug`), modifier options can be added to the selected adoption
level. Note it is invalid to use these options without first specifying a
`bound-check*` level option (i.e. any level except "nothing").
Furthermore, the bound-check level option must appear before any modifiers (see examples below).

* `bound-checks-new-checks`: If building with `-fbounds-safety` this causes
  `-fbounds-safety-bringup-missing-checks` to be added to the compiler flags.

Examples:

```
# ok: `-fbounds-safety -fbounds-safety-bringup-missing-checks` passed to compiler
test.c optional bounds-checks bound-checks-new-checks

# invalid: An adoption level that's not "nothing" needs to be specified
test.c optional bound-checks-new-checks

# invalid: `bounds-checks` needs to be specified first
test.c optional bound-checks-new-checks bounds-checks
```

## The process of enabling bound-checks

`bound-checks` is the final, desirable bounds checking adoption level
configuration option. We do not enable `bound-checks` lightly, as it can
introduce new reasons that xnu panics. We have found that the following process
consistently helps land code changes that stick, and help reduce the likelihood
of introducing problems that turn into bad kernels.

### Step 1: adopt -fbounds-safety at desk

When enabling -fbounds-safety, clang generates new diagnostics that ensure at
compile-time that bounds could be known at runtime (if necessary) for all
pointers, and new diagnostics for when a bounds check is likely (or guaranteed)
to fail at runtime. The first step to adopting -fbounds-safety is making code
changes to xnu such that it builds without any diagnostics, and testing at desk
that your changes did not impact kernel functionality.

For this step, you use `bound-checks-debug`. `bound-checks-debug` enables the
entire breadth of -fbounds-safety diagnostics and gives you the most easily
debugged bounds checks. You should also use bound-checks-debug for xnu changes
that you send to integration testing.

### Step 2: separate adoption from enablement

Once you're confident in your code changes, everything builds, at-desk testing
is successful and integration testing is happy, you start two pull requests:

* one pull request with the necessary adoption code changes, configuring the
  file to build with `bound-checks-pending`;
* one pull request that changes `bound-checks-pending` to `bound-checks-soft`.

This strategy can save your change and other people's changes even in the face
of small errors. Read on to "where bound-checks-soft comes in" for more details.

#### Where bound-checks-pending comes in

The configuration status quo of any file in xnu is to build with no options
relating to -fbounds-safety. In this mode, -fbounds-safety's `__indexable` and
`__bidi_indexable` keywords are **undefined**. It is a syntax error to use them.
This is because `__indexable` and `__bidi_indexable` pointers are not
ABI-compatible with plain C: if they were defined to nothing instead, and a use
of `__indexable` or `__bidi_indexable` slipped into a header used by a set of
files heterogeneously enabling -fbounds-safety, they could cause ABI breaks that
would manifest as opaque runtime crashes instead of compile-time errors.

However, adopting -fbounds-safety may require the explicit use of `__indexable`
or `__bidi_indexable` pointers that are confined to the file being modified.
Until `bound-checks-soft` is enabled, it must still be possible to build that
file without -fbounds-safety. This is where `bound-checks-pending` comes in:
this flag causes `__indexable` and `__bidi_indexable` to expand to nothing, and
it disables warnings that will frequently trip in plain C files that are
compatible with -fbounds-safety (such as -Wself-assign). This allows files that
are compatible with -fbounds-safety to continue to build without it, while
minimizing the risk of ABI incompatibilities.

#### Where bound-checks-soft comes in

Using `bound-checks-soft` means that if a problem slips through qualification,
the kernel is still probably livable. A kernel that is unlivable due to panics
creates significant drag over the entire software development organization, and
fixing it will be a same-day emergency that you will need to firefight and then
root-cause. This **will** take precedence over any other work that you could
rather be doing. On the other hand, "soft traps" generate telemetry without
panicking. Kernels with known soft trap triggers are un-shippable, but they may
still be livable. As a result, fixing these problems is merely very important.

`bound-checks-soft` is enabled separately from the code change because even
though `bound-checks-soft` is ideally non-fatal, failing a bounds check in
certain conditions can still result in an un-livable kernel (for instance,
if a check fails in a long, tight loop). If such a serious issue slips into
qualification, integrators only need to back out the `bound-checks-soft` change
(falling back to `bound-checks-pending`) instead of reverting your entire
change. Reverting entire changes is a very destructive integration action: any
_other_ changes that rely on your modifications may need to be cascaded out of
the build as well. Given unfortunate-enough timing, there _may not be time_ to
re-nominate feature work that must be backed out. Significant -fbounds-safety
adoption experience in xnu and other projects has taught us that bundling in
non-trivial code changes with the enablement of -fbounds-safety is a recipe for
sadness and reprised work.

#### Where bound-checks-seed comes in

If you want to enable `bound-checks` for internal users but want to use
`bound-checks-soft` for external users in order to collect telemetry
(e.g. during seeding), use `bound-checks-seed`.
The expectation is that, once the telemetry is collected, you will change the
file to `bound-checks` or disable -fbounds-safety.
Due to security concerns, namely non fatal traps, `bound-checks-seed`
is not meant to be shipped to customers outside of seeding.

### Step 3: enable bound-checks

We let changes with `bound-checks-soft` steep in internal releases to build up
confidence that bounds checks don't trip during regular operations. During this
period, failing bounds checks create telemetry events that are collected by
XNU engineers instead of bringing down the system. Although failing bounds
checks are never desirable, it is better to catch them at that stage than at any
point after.

Once we have confidence that a file doesn't cause issues when -fbounds-safety is
enabled, we can change `bound-checks-soft` to the plain `bound-checks`. This is
simply done with another pull request.

Read "where bound-checks-seed comes in" for a different approach if you need
a higher confidence level before enabling `bound-checks`.

# XNU kernel: XNU Build Consolidation

Making xnu build more efficently when targetting several devices at once.

### Introduction and motivation

XNU is supported on approximately 20 different targets. Whilst in some cases the differences between two
given targets are small (e.g. when they both support the same ISA), XNU has traditionally required to have
separate builds in cases where the topology of the targets differ (for example, when they feature different
core/cluster counts or cache sizes). Similarly, SoC-specific fix-ups are usually conditionally compiled
based on the target.

Given the time it takes to compile all three different variants (release, debug and development) for each
supported SoC, usually several times a day for various teams across Apple, the goal of this project was to
reduce the number of existing builds, as well as to set up a simple framework that makes it easier to share
builds across different SoCs moving forward.

Although this effort could be extended to KEXTs, and hence lead to shared KernelCaches across devices, the
scope of this document only includes XNU. In cases where KEXTs also differ across targets, or perhaps the
required KEXTs are completely different in the first place, the kernel still needs to be linked
appropriately with different sets of KEXTs and hence KernelCaches cannot be shared.

### Changes required in XNU

The kernel itself is relatively SoC-agnostic, although strongly architecture-dependent; this is because most
of the SoC-specific aspects of the KernelCache are abstracted by the KEXTs. Things that pertain to the
kernel include:

* Number of cores/clusters in the system, their physical IDs and type.
* Addresses of PIO registers that are to be accessed from the XNU side.
* L1/L2 cache geometry parameters (e.g. size, number of set/ways).
* Just like other components, the kernel has its share of responsibility when it comes to setting up HID
registers and applying fix-ups at various points during boot or elsewhere at runtime.
* Certain kernel-visible architectural features are optional, which means that two same-generation SoCs may
still differ in their feature set.

All of these problems can be solved through a mix of relying more heavily on device tree information and
performing runtime checks. The latter is possible because both the ARM architecture and the Apple's
extensions provide r/o registers that can be checked at runtime to discover supported features as well as
various CPU-specific parameters.

#### Obtaining cache geometry parameters at runtime

Although not often, the kernel may still require deriving, one way or another, parameters like cache sizes
and number of set/ways. XNU needs most of this information to perform set/way clean/invalidate operations.
Prior to this work, these values were hardcoded for each supported target in `proc_reg.h`, and used in
`caches_asm.s`. The ARM architecture provides the `CCSIDR_EL1` register, which can be used in conjunction
with `CSSELR_EL1` to select the target cache and obtain geometry information.

#### Performing CPU/Revision-specific checks at runtime

CPU and revision checks may be required at various places, although the focus here has been the application
of tunables at boot time.

Tunables are often applied:

* On a specific core type of a specific SoC.
* On a subset of all of the CPU revisions.
* On all P-cores or all E-cores.

This has led in the past to a number of nested, conditionally-compiled blocks of code that are not easy to
understand or manage as new tunables are added or SoCs/revisions are deprecated.

The changes applied as part of this work focus mainly on:

1. Decoupling the tunable-application code from `start.s`.
2. Splitting the tunable-application code across different files, one per supported architecture (e.g.
`tunables_h7.h`, or `tunables_h11.h`).
3. Providing "templates" for the most commonly-used combinations of tunables.
4. Providing a family of assembly macros that can be used to conditionally execute code on a specific core
type, CPU ID, revision(s), or a combination of these.

All of the macros live in the 64-bit version of `proc_reg.h`, and are SoC-agnostic; they simply check the
`MIDR_EL1` register against a CPU revision that is passed as a parameter to the macro, where applicable.
Similarly, where a block of code is to be executed on a core type, rather than a specific core ID, a couple
of the provided macros can check this against `MPIDR_EL1`.

#### Checking for feature compatibility at runtime

Some architectural features are optional, which means that, when disabled at compile-time, this may cause
two same-generation SoCs to diverge.

Rather than disabling features, and assuming this does not pose security risks or performance regressions,
the preferred approach is to compile them in, but perform runtime checks to enable/disable them, possibly in
early boot. The way these checks are performed varies from feature to feature (for example, VHE is an ARM
feature, and the ARM ARM specifies how it can be discovered). For Apple-specific features, these are all
advertised through the `AIDR_EL1` register. One of the changes is the addition of a function,
ml_feature_supported(), that may be used to check for the presence of a feature at runtime.

#### Deriving core/cluster counts from device tree

One of the aspects that until now has been hardcoded in XNU is the system topology: number of cores/clusters
and their physical IDs. This effort piggybacks on other recent XNU changes which aimed to consolidate
topology-related information into XNU, by parsing it from the device tree and exporting it to KEXTs through
well-defined APIs.

Changes applied as part of the XNU consolidation project include:

* Extending the `ml_*` API to extract cluster information from the topology parser. New APIs include the following:
    * `ml_get_max_cluster_number()`
    * `ml_get_cluster_count()`
    * `ml_get_first_cpu_id()`
* Removing hardcoded core counts (`CPU_COUNT`) and cluster counts (`ARM_CLUSTER_COUNT`) from XNU, and
replacing them with `ml_*` calls.
* Similarly, deriving CPU physical IDs from the topology parser.

#### Allocating memory that is core size/cluster size/cache size aligned

In some cases, certain statically-allocated arrays/structures need to be cache line-aligned, or have one
element per core or cluster. Whilst this information is not known precisely at compile time anymore, the
following macros have been added to provide a reasonably close upper bound:

* `MAX_CPUS`
* `MAX_CPU_CLUSTERS`
* `MAX_L2_CLINE`

These macros are defined in `board_config.h`, and should be set to the same value for a group of targets
sharing a single build. Note that these no longer reflect actual counts and sizes, and the real values need
to be queried at runtime through the `ml_` API.

The L1 cache line size is still hardcoded, and defined as `MMU_CLINE`. Since this value is always the same
and very often checked at various places across XNU and elsewhere, it made sense to keep it as a compile
time macro rather than relying on runtime checks.

#### Restrictions on conditional compilation

Currently, a family of per-SoC macros are defined at build time to enable XNU to conditionally compile code
for different targets. These are named `ARM[64]_BOARD_CONFIG_[TARGET_NAME]`, and have historically been used
in different places across the kernel; for example, when applying tunables, various fixes, or enabling
disabling features. In order not to create divergences in the future across same-generation SoCs, but also
to keep the codebase consistent, the recommendation is to avoid the use of these macros whenever possible.

Instead, XNU itself defines yet another family of macros that are defined for all targets of a particular
generation. These are named after the P-CORE introduced by each (for example, `APPLEMONSOON`, or
`APPLEVORTEX`), and are preferred over the SoC-specific ones. Where a generation macro is not enough to
provide correctness (which happens, for example, when the code block at hand should not be executed on a
given SoC of the same family), appropriate runtime checks can be performed inside the conditionally-compiled
code block. `machine_read_midr()` and `get_arm_cpu_version()` may be used for this purpose.

# XNU kernel: XNU Version Number

Incorporating the version number into xnu's build.

### Overview

The first line of the generated file `$(OBJROOT)/xnuVersion` contains the
version number for the kernel being built. All other instances of the kernel
version in xnu are derived from that file.

### Generating the XNU version number

The buildsystem (`makedefs/MakeInc.kernel`) generates the `xnuVersion` file by
deriving the xnu version from the SDK or KDK that xnu is being built against.
The xnu version number is read from the `CFBundleVersion` property of
the `System/Library/Extensions/System.kext/Info.plist` file in the SDK or KDK.

#### Customizing the XNU version number

The derivation above can be bypassed and the xnu version customized by setting
the `RC_DARWIN_KERNEL_VERSION` variable in the environment or overriding it on
the `make` command line.

### Format of the XNU version number

The format of the version number must conform to the version resource format
as described in [TN1132]
(https://web.archive.org/web/20090330032438/http://developer.apple.com/technotes/tn/tn1132.html).

In particular, the string is formatted as: `J[.N[.R[S[L]]]]`, where:

* `J` represents the kernel major version number (integer)
* `N` represents the kernel minor version number (integer)
* `R` represents the kernel revision number (integer)
* `S` represents the kernel build stage (one of `d`, `a`, `b`, or `r`)
* `L` represents the kernel pre-release level (integer)

### Using the XNU version number

The correct way to make use of the kernel version within kernel code or a
kext is to include `<libkern/version.h>`.  This header contains defines that
can be used for build-time version logic and prototypes for variables that can
be used for run-time version logic.

# XNU kernel: XNU debugging

Debugging XNU through kernel core files or with a live device.

### Overview

XNU’s debugging macros are compatible with Python 3.9+. Please be careful about pulling
in the latest language features. Some users are living on older Xcodes and may not have the newest
Python installed.

### General coding tips

#### Imports

The current implementation re-exports a lot of submodules through the XNU main module. This leads to some
surprising behavior:

* Name collisions at the top level may override methods with unexpected results.
* New imports may change the order of imports, leading to some surpising side effects.

Please avoid `from xnu import *` where possible and always explicitly import only what is
required from other modules.

#### Checking the type of an object

Avoid testing for a `type` explicitly like `type(obj) == type`.
Instead, always use the inheritance-sensitive `isinstance(obj, type)`.

#### Dealing with binary data

It’s recommended to use **bytearray**, **bytes**, and **memoryviews** instead of a string.
Some LLDB APIs no longer accept a string in place of binary data in Python 3.

#### Accessing large amounts of binary data (or accessing small amounts frequently)

In case you're planning on accessing large contiguous blocks of memory (e.g. reading a whole 10KB of memory),
or you're accessing small semi-contiguous chunks (e.g. if you're parsing large structured data), then it might
be hugely beneficial performance-wise to make use of the `io.SBProcessRawIO` class. Furthermore, if you're in
a hurry and just want to read one specific chunk once, then it might be easier to use `LazyTarget.GetProcess().ReadMemory()`
directly.

In other words, avoid the following:

```
data_ptr = kern.GetValueFromAddress(start_addr, 'uint8_t *')
with open(filepath, 'wb') as f:
    f.write(data_ptr[:4096])
```

And instead use:

```
from core.io import SBProcessRawIO
import shutil

io_access = SBProcessRawIO(LazyTarget.GetProcess(), start_addr, 4096)
with open(filepath, 'wb') as f:
    shutil.copyfileobj(io_access, f)
```

Or, if you're in a hurry:

```
err = lldb.SBError()
my_data = LazyTarget.GetProcess().ReadMemory(start_addr, length, err)
if err.Success():
    # Use my precious data
    pass
```

For small semi-contiguous chunks, you can map the whole region and access random chunks from it like so:

```
from core.io import SBProcessRawIO

io_access = SBProcessRawIO(LazyTarget.GetProcess(), start_addr, size)
io_access.seek(my_struct_offset)
my_struct_contents = io_access.read(my_struct_size)
```

Not only that, but you can also tack on a BufferedRandom class on top of the SBProcessRawIO instance, which
provides you with buffering (aka caching) in case your random small chunk accesses are repeated:

```
from core.io import SBProcessRawIO
from io import BufferedRandom

io_access = SBProcessRawIO(LazyTarget.GetProcess(), start_addr, size)
buffered_io = BufferedRandom(io_access)
# And then use buffered_io for your accesses
```

#### Encoding data to strings and back

All strings are now `unicode` and must be converted between binary data and strings explicitly.
When no explicit encoding is selected then UTF-8 is the default.

```
mystring = mybytes.decode()
mybytes = mystring.encode()
```
In most cases **utf-8** will work but be careful to be sure that the encoding matches your data.

There are two options to consider when trying to get a string out of the raw data without knowing if
they are valid string or not:

* **lossy conversion** - escapes all non-standard characters in form of ‘\xNNN’
* **lossless conversion** - maps invalid characters to special unicode range so it can reconstruct
the string precisely

Which to use depends on the transformation goals. The lossy conversion produces a printable string
with strange characters in it. The lossless option is meant to be used when a string is only a transport
mechanism and needs to be converted back to original values later.

Switch the method by using `errors` handler during conversion:

```
# Lossy escapes invalid chars
b.decode('utf-8', errors='`backslashreplace'`)
# Lossy removes invalid chars
b.decode('utf-8', errors='ignore')
# Loss-less but may likely fail to print()
b.decode('utf-8', errors='surrogateescape')
```

#### Dealing with signed numbers

Python's int has unlimited precision. This may be surprising for kernel developers who expect
the behavior follows twos complement.

Always use **unsigned()** or **signed()** regardless of what the actual underlying type is
to ensure that macros use the correct semantics.

### Testing changes

Please check documentation here: <doc:macro_testing>

#### Coding style

Use a static analyzer like **pylint** or **flake8** to check the macro source code:

```
$ python3 -m pip install --user pylint flake8

# Run the lint either by setting your path to point to one of the runtimes
# or through python
$ python3 -m pylint <src files/dirs>
$ python3 -m flake8 <src files/dirs>
```

#### Correctness

Ensure the macro matches what LLDB returns from the REPL. For example, compare `showproc(xxx)` with `p/x *(proc_t)xxx`.

```
# 1. Run LLDB with debug options set
$ DEBUG_XNU_LLDBMACROS=1 xcrun -sdk <sdk> lldb -c core <dsympath>/mach_kernel

# 2. Optionally load modified operating system plugin
(lldb) settings set target.process.python-os-plugin-path <srcpath>/tools/lldbmacros/core/operating_system.py

# 3. Load modified scripts
(lldb) command script import <srcpath>/tools/lldbmacros/xnu.py

# 4. Exercise macros
```

Depending on the change, test other targets and architectures (for instance, both Astris and KDP).

#### Regression

This is simpler than previous step because the goal is to ensure behavior has not changed.
You can speed up few things by using local symbols:

```
# 1. Get a coredump from a device and kernel UUID
# 2. Grab symbols with dsymForUUID
$ dsymForUUID --nocache --copyExecutable --copyDestination <dsym path>

# 3. Run lldb with local symbols to avoid dsymForUUID NFS

$ xcrun -sdk <sdk> lldb -c core <dsym_path>/<kernel image>
```

The actual steps are identical to previous testing. Run of a macro to different file with `-o <outfile>`
option. Then run `diff` on the outputs of the baseline and modified code:

* No environment variables to get baseline
* Modified dSYM as described above

It’s difficult to make this automated:

* Some macros needs arguments which must be found in a core file.
* Some macros take a long time to run against a target (more than 30 minutes). Instead, a core dump
  should be taken and then inspected afterwards, but this ties up a lab device for the duration of the
  test.
* Even with coredumps, testing the macros takes too long in our automation system and triggers the
  failsafe timeout.

#### Code coverage

Use code coverage to check which parts of macros have actually been tested.
Install **coverage** lib with:

```
$ python3 -m pip install --user coverage
```

Then collect coverage:.

```
(lldb) xnudebug coverage /tmp/coverage.cov showallstacks

...

Coverage info saved to: "/tmp/coverage.cov"
```

You can then run `coverage html --data-file=/tmp/coverage.cov` in your terminal
to generate an HTML report.

Combine coverage from multiple files:

```
# Point PATH to local python where coverage is installed.
$ export PATH="$HOME/Library/Python/3.8/bin:$PATH"

# Use --keep to avoid deletion of input files after merge.
$ coverage combine --keep <list of .coverage files or dirs to scan>

# Get HTML report or use other subcommands to inspect.
$ coverage html
```

It is possible to start coverage collection **before** importing the operating system library and
loading macros to check code run during bootstrapping.

For this, you'll need to run coverage manually:
## 1. Start LLDB

## 2. Load and start code coverage recording.
(lldb) script import coverage
(lldb) script cov = coverage.Coverage(data_file=_filepath_)
(lldb) script cov.start()

## 3. Load macros

## 4. Collect the coverage.
(lldb) script cov.stop()
(lldb) script cov.save()

#### Performance testing

Some macros can run for a long time. Some code may be costly even if it looks simple because objects
aren’t cached or too many temporary objects are created. Simple profiling is similar to collecting
code coverage.

First setup your environment:

```
# Install gprof2dot
$ python3 -m pip install gprof2dot
# Install graphviz
$ brew install graphviz
```

Then to profile commands, follow this sequence:

```
(lldb) xnudebug profile /tmp/macro.prof showcurrentstacks
[... command outputs ...]

   Ordered by: cumulative time
   List reduced from 468 to 30 due to restriction <30>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
   [... profiling output ...]

Profile info saved to "/tmp/macro.prof"
```

Then to visualize callgraphs in context, in a separate shell:

```
# Now convert the file to a colored SVG call graph
$ python3 -m gprof2dot -f pstats /tmp/macro.prof -o /tmp/call.dot
$ dot -O -T svg /tmp/call.dot

# and view it in your favourite viewer
$ open /tmp/call.dot.svg
```

### Debugging your changes

#### Get detailed exception report

The easiest way to debug an exception is to re-run your macro with the `--debug` option.
This turns on more detailed output for each stack frame that includes source lines
and local variables.

#### File a radar

To report an actionable radar, please use re-run your failing macro with `--radar`.
This will collect additional logs to an archive located in `/tmp`.

Use the link provided to create a new radar.

#### Debugging with pdb

YES, It is possible to use a debugger to debug your macro!

The steps are similar to testing techniques described above (use scripting interactive mode). There is no point to
document the debugger itself. Lets focus on how to use it on a real life example. The debugger used here is PDB which
is part of Python installation so works out of the box.

Problem: Something wrong is going on with addkext macro. What now?

    (lldb) addkext -N com.apple.driver.AppleT8103PCIeC
    Failed to read MachO for address 18446741875027613136 errormessage: seek to offset 2169512 is outside window [0, 1310]
    Failed to read MachO for address 18446741875033537424 errormessage: seek to offset 8093880 is outside window [0, 1536]
    Failed to read MachO for address 18446741875033568304 errormessage: seek to offset 8124208 is outside window [0, 1536]
	...
	Fetching dSYM for 049b9a29-2efc-32c0-8a7f-5f29c12b870c
    Adding dSYM (049b9a29-2efc-32c0-8a7f-5f29c12b870c) for /Library/Caches/com.apple.bni.symbols/bursar.apple.com/dsyms/StarE/AppleEmbeddedPCIE/AppleEmbeddedPCIE-502.100.35~3/049B9A29-2EFC-32C0-8A7F-5F29C12B870C/AppleT8103PCIeC
    section '__TEXT' loaded at 0xfffffe001478c780

There is no exception, lot of errors and no output. So what next?
Try to narrow the problem down to an isolated piece of macro code:

  1. Try to get values of globals through regular LLDB commands
  2. Use interactive mode and invoke functions with arguments directly.

After inspecting addkext macro code and calling few functions with arguments directly we can see that there is an
exception in the end. It was just captured in try/catch block. So the simplified reproducer is:

    (lldb) script
    >>> import lldb
    >>> import xnu
    >>> err = lldb.SBError()
    >>> data = xnu.LazyTarget.GetProcess().ReadMemory(0xfffffe0014c0f3f0, 0x000000000001b5d0, err)
    >>> m = macho.MemMacho(data, len(data))
    Traceback (most recent call last):
      File "<console>", line 1, in <module>
      File ".../lldbmacros/macho.py", line 91, in __init__
        self.load(fp)
      File ".../site-packages/macholib/MachO.py", line 133, in load
        self.load_header(fh, 0, size)
      File ".../site-packages/macholib/MachO.py", line 168, in load_header
        hdr = MachOHeader(self, fh, offset, size, magic, hdr, endian)
      File ".../site-packages/macholib/MachO.py", line 209, in __init__
        self.load(fh)
      File ".../lldbmacros/macho.py", line 23, in new_load
        _old_MachOHeader_load(s, fh)
      File ".../site-packages/macholib/MachO.py", line 287, in load
        fh.seek(seg.offset)
      File ".../site-packages/macholib/util.py", line 91, in seek
        self._checkwindow(seekto, "seek")
      File ".../site-packages/macholib/util.py", line 76, in _checkwindow
        raise IOError(
    OSError: seek to offset 9042440 is outside window [0, 112080]

Clearly an external library is involved and execution flow jumps between dSYM and the library few times.
Lets try to look around with a debugger.

    (lldb) script
	# Prepare data variable as described above.

	# Run last statement with debugger.
	>>> import pdb
	>>> pdb.run('m = macho.MemMacho(data, len(data))', globals(), locals())
	> <string>(1)<module>()

	# Show debugger's help
	(Pdb) help

It is not possible to break on exception. Python uses them a lot so it is better to put a breakpoint to source
code. This puts breakpoint on the IOError exception mentioned above.

	(Pdb) break ~/Library/Python/3.8/lib/python/site-packages/macholib/util.py:76
    Breakpoint 4 at ~/Library/Python/3.8/lib/python/site-packages/macholib/util.py:76

You can now single step or continue the execution as usuall for a debugger.

    (Pdb) cont
    > /Users/tjedlicka/Library/Python/3.8/lib/python/site-packages/macholib/util.py(76)_checkwindow()
    -> raise IOError(
    (Pdb) bt
      /Volumes/.../Python3.framework/Versions/3.8/lib/python3.8/bdb.py(580)run()
    -> exec(cmd, globals, locals)
      <string>(1)<module>()
      /Volumes/...dSYM/Contents/Resources/Python/lldbmacros/macho.py(91)__init__()
    -> self.load(fp)
      /Users/.../Library/Python/3.8/lib/python/site-packages/macholib/MachO.py(133)load()
    -> self.load_header(fh, 0, size)
      /Users/.../Library/Python/3.8/lib/python/site-packages/macholib/MachO.py(168)load_header()
    -> hdr = MachOHeader(self, fh, offset, size, magic, hdr, endian)
      /Users/.../Library/Python/3.8/lib/python/site-packages/macholib/MachO.py(209)__init__()
    -> self.load(fh)
      /Volumes/...dSYM/Contents/Resources/Python/lldbmacros/macho.py(23)new_load()
    -> _old_MachOHeader_load(s, fh)
      /Users/.../Library/Python/3.8/lib/python/site-packages/macholib/MachO.py(287)load()
    -> fh.seek(seg.offset)
      /Users/.../Library/Python/3.8/lib/python/site-packages/macholib/util.py(91)seek()
    -> self._checkwindow(seekto, "seek")
    > /Users/.../Library/Python/3.8/lib/python/site-packages/macholib/util.py(76)_checkwindow()
    -> raise IOError(

Now we can move a frame above and inspect stopped target:

    # Show current frame arguments
    (Pdb) up
    (Pdb) a
    self = <fileview [0, 112080] <macho.MemFile object at 0x1075cafd0>>
    offset = 9042440
    whence = 0

    # globals, local or expressons
    (Pdb) p type(seg.offset)
    <class 'macholib.ptypes.p_uint32'>
    (Pdb) p hex(seg.offset)
    '0x89fa08'

    # Find attributes of a Python object.
    (Pdb) p dir(section_cls)
    ['__class__', '__cmp__', ... ,'reserved3', 'sectname', 'segname', 'size', 'to_fileobj', 'to_mmap', 'to_str']
    (Pdb) p section_cls.sectname
    <property object at 0x1077bbef0>

Unfortunately everything looks correct but there is actually one ineteresting frame in the stack. The one which
provides the offset to the seek method. Lets see where we are in the source code.

    (Pdb) up
    > /Users/tjedlicka/Library/Python/3.8/lib/python/site-packages/macholib/MachO.py(287)load()
    -> fh.seek(seg.offset)
    (Pdb) list
    282  	                        not_zerofill = (seg.flags & S_ZEROFILL) != S_ZEROFILL
    283  	                        if seg.offset > 0 and seg.size > 0 and not_zerofill:
    284  	                            low_offset = min(low_offset, seg.offset)
    285  	                        if not_zerofill:
    286  	                            c = fh.tell()
    287  ->	                            fh.seek(seg.offset)
    288  	                            sd = fh.read(seg.size)
    289  	                            seg.add_section_data(sd)
    290  	                            fh.seek(c)
    291  	                        segs.append(seg)
    292  	                # data is a list of segments

Running debugger on working case and stepping through the load() method shows that this code is not present.
That means we are broken by a library update! Older versions of library do not load data for a section.

# XNU kernel: Extensible Paniclog

This documentation discusses the API and features of the extensible paniclog in XNU's panic flow.

### Overview

With this feature we want to provide an infrastructure for kexts / dexts to insert their system state into the paniclog. Currently there is no way of knowing the kext or dext state unless we take a full coredump. With this feature, they can drop relevant state information that will end up in the paniclog and can be used to triage panics.

### UUID ↔ buffer data mapping

All clients who adopt this infrastructure will have to use a UUID that maps to a format of the buffer data. Clients will have to provide a mapping that specifies how to decode the data. This mapping will be used to decode the data in DumpPanic or a tool integrated into MPT.

### IOKit APIs

Source Code: `iokit/IOKit/IOExtensiblePaniclog.h`

```c
static bool createWithUUID(uuid_t uuid, const char *data_id, uint32_t max_len, ext_paniclog_create_options_t options, IOExtensiblePaniclog **out);
```

This is the first API that is called by a kext to initialize an IOExtensiblePaniclog instance. It takes a UUID, data_id, max len, and options as input and emits an instance in the out pointer. The data id takes a short description of the buffer and the maximum length is 32 bytes.

```c
int setActive();
int setInactive();
```

These functions are called to make an IOExtensiblePaniclog instance active or inactive. An instance is collected and put into the panic file only if it's active. It's ignored in the panic path if it's inactive.

```c
int insertData(void *addr, uint32_t len);
```

This function inserts the data pointed to by addr into the IOExtensiblePaniclog instance. It will copy the data into the buffer from offset 0.

```c
int appendData(void *addr, uint32_t len);
```

This function appends the data pointed to by addr into the IOExtensiblePaniclog instance. It will position the data after the previous insert or append.

```c
void *claimBuffer();
```

This function returns the buffer of the IOExtensiblePaniclog instance. This function also sets the used length of the handle to the max length. The entire buffer is copied out when the system panic after this function call. yieldBuffer() has to be called before using insertData() or appendData().

```c
int yieldBuffer(uint32_t used_len);
```

This function is called to yield the buffer and set the used_len for the buffer.

```c
int setUsedLen(uint32_t used_len)
```

This function is called to set the used len of the buffer.

### DriverKit APIs

Source Code: `iokit/DriverKit/IOExtensiblePaniclog.iig`

```cpp
static kern_return_t Create(OSData *uuid, OSString *data_id, uint32_t max_len, IOExtensiblePaniclog **out);
```

This is first API that is called by a dext to initialize an IOExtensiblePaniclog instance. It takes a UUID, data_id and the max len as input and emits an instance in the out pointer. The data id takes a short description of the buffer and the maximum length is 32 bytes.

```cpp
kern_return_t SetActive();
kern_return_t SetInactive();
```

These functions are called to make an IOExtensiblePaniclog instance active or inactive. An instance is collected and put into the panic file only if it's active. It's ignored in the panic path if it's inactive.

```cpp
kern_return_t InsertData(OSData *data);
```

This function inserts the data pointed to by addr into the IOExtensiblePaniclog instance. It will copy the data into the buffer from offset 0.

```cpp
kern_return_t AppendData(OSData *data);
```

This function appends the data pointed to by addr into the IOExtensiblePaniclog instance. It will position the data after the previous insert or append.

```cpp
kern_return_t ClaimBuffer(uint64_t *addr, uint64_t *len);
```

This function is called to get a pointer to the ext paniclog buffer. After this function is called, the user is responsible for copying data into the buffer. The entire buffer is copied when a system panics. After claiming the buffer, YieldBuffer() has to be called to set the used_len of the buffer before calling InsertData() or AppendData().

```cpp
kern_return_t YieldBuffer(uint32_t used_len);
```

This function is called to yield the buffer and set the used_len for the buffer.

```cpp
kern_return_t SetUsedLen(uint32_t used_len);
```

This function is called to set the used len of the buffer.

### Low-Level Kernel APIs

Source Code: `osfmk/kern/ext_paniclog.h`

#### ExtensiblePaniclog Handle Struct

```c
typedef struct ext_paniclog_handle {
	LIST_ENTRY(ext_paniclog_handle) handles;
	uuid_t uuid;
	char data_id[MAX_DATA_ID_SIZE];
	void *buf_addr;
	uint32_t max_len;
	uint32_t used_len;
    ext_paniclog_create_options_t options;
    ext_paniclog_flags_t flags;
	uint8_t active;
} ext_paniclog_handle_t;
```

We employ handles in XNU to guarantee the effective management of buffer lifecycles, prevent nested panics from occurring during access from the panic path, and build a durable and expandable API. The primary reason for using handles is to allow XNU to oversee the entire buffer lifecycle. By keeping track of the buffer's state and managing its deallocation, we can avoid potential issues that may arise during panic scenarios.

```c
ext_paniclog_handle_t *ext_paniclog_handle_alloc_with_uuid(uuid_t uuid, const char *data_id, uint32_t max_len, ext_paniclog_create_options_t);
```

This function will be called to initialize a buffer of the specified length. For all subsequent operations we use this handle as input. It takes a UUID, data_id, max len, and options as input and emits an instance in the out pointer. The data id takes a short description of the buffer and the maximum length is 32 bytes. This function will return a handle on success and NULL on failure.

```c
int ext_paniclog_handle_set_active(ext_paniclog_handle_t *handle);
```

This function sets the handle as active. In active state, this buffer will get picked up by the panic path and put into the panic file.

```c
int ext_paniclog_handle_set_inactive(ext_paniclog_handle_t *handle);
```

This function sets the handle as inactive.

```c
void ext_paniclog_handle_free(ext_paniclog_handle_t *handle)
```

This functions deallocates all the memory that is allocated in the alloc function. The handle has to a be a valid and this function should only be called after handle_alloc is called.

```c
int ext_paniclog_insert_data(ext_paniclog_handle_t *handle, void *addr, size_t len)
```

This function is called to insert the data from a buffer to the handle buffer. This function will take a handle that has been previously allocated, an address to the buffer and length of the buffer. This function will return 0 on success and a negative value on failure.

```c
int ext_paniclog_append_data(ext_paniclog_handle_t *handle, void *addr, uint32_t len);
```

This function is called to append to the data that is already present in the buffer.

```c
void *ext_paniclog_get_buffer(ext_paniclog_handle_t *handle)
```

This function is called to get a pointer to the ext paniclog buffer. To modify the buffer after getting the pointer use the `ext_paniclog_claim_buffer()`.

```c
void *ext_paniclog_claim_buffer(ext_paniclog_handle_t *handle);
```

This function is called to get a pointer to the ext paniclog buffer. After this function is called, the user is responsible for copying data into the buffer. The entire buffer is copied when a system panics. After claiming the buffer, `ext_paniclog_yield_buffer()` has to be called to set the `used_len` of the buffer before calling `ext_paniclog_insert_data()` or `ext_paniclog_append_data()`.

```c
int ext_paniclog_yield_buffer(ext_paniclog_handle_t *handle, uint32_t used_len);
```

This function is called to yield the buffer and set the used_len for the buffer.

```c
int ext_paniclog_set_used_len(ext_paniclog_handle_t *handle, uint32_t used_len);
```

This function is called to set the used len of the buffer.

### panic_with_data APIs

```c
void panic_with_data(uuid_t uuid, void *addr, uint32_t len, uint64_t debugger_options_mask, const char *format, ...);
```

This function is called when a kernel client is panicking and wants to insert the data into the extensible panic log. We treat this as a special case and put this data at the start of the extensible panic log region. The client has to supply the UUID to decode the buffer that is pushed to the paniclog.

```c
int panic_with_data(char *uuid, void *addr, uint32_t len, uint32_t flags, const char *msg);
```

This provides the same functionality as panic_with_data() for userspace clients.

### Special Options

#### EXT_PANICLOG_OPTIONS_ADD_SEPARATE_KEY

If the `EXT_PANICLOG_OPTIONS_ADD_SEPARATE_KEY` option is set when creating an ExtensiblePaniclog handle, the Data ID / buffer data (key / value) pair will be added directly to the paniclog instead of under the "ExtensiblePaniclog" key.

### Implementation

#### Estimating the panic log size

We want to add the utilization metrics of the panic log to the panic.ips file. This will give us an idea of the percentage of the panic log we currently use and how big each section in the panic log is. We will use this data to estimate how big the other log section usually is and ensure that we leave enough space for this section when inserting the extensible panic log. We will cut off the extensible panic log if we cannot fit all the buffers into the free region.

#### Registering a buffer + Writing data to the buffer

We have APIs exposed at different layers so that a client can use whatever suits it best. In DriverKit and IOKit cases, they call the `createWithUUID` or `Create` methods to create an IOExtensiblePaniclog instance and use that instance to insert or append data to a buffer.

Lower level clients use `ext_paniclog_handle_alloc_with_uuid` to allocate a handle and use that handle to insert data using `ext_paniclog_insert_data` and `ext_paniclog_append_data` functions.

When a kernel client is panicking, it has the option to call `panic_with_data()`, which just takes a UUID, buffer address and length. This API makes sure that we copy this data in to the extensible panic log.

#### Insert data into the extended panic log

Current structure of the panic log is as follows:

```
-------------------------
-      Panic Header     -
-------------------------
-                       -
-       Panic Log       -
-                       -
-------------------------
-                       -
-      Stack shots      -
-                       -
-------------------------
-                       -
-       Other Log       -
-                       -
-------------------------
-       Misc Data       -
-------------------------
-                       -
-                       -
-         Free          -
-                       -
-                       -
-------------------------
```

We want to use the free part of the panic log to insert the extensible panic log. After we insert the stackshots, we calculate and see how much space we have in the panic log to insert the extensible panic log. These calculations will use the data that we collect from our utilization metrics and leave out space for the other log section. We then go through the ext_paniclog linked list and start inserting the buffers into the panic log region until we fill out size we calculated. After this, we move onto inserting data into the other log section.

### Format / structure of the extensible panic log:

```
+---------+------------+---------+---------+------------+------------+---------+---------+---------+-----------+------------+----------+
|         |            |         |         |            |            |         |         |         |           |            |          |
|Version  | No of logs | UUID 1  | Flags 1 | Data ID 1  | Data len 1 | Data 1  | UUID 2  | Flags 2 | Data ID 2 | Data len 2 | Data 2   |
|         |            |         |         |            |            |         |         |         |           |            |          |
+---------+------------+---------+---------+------------+------------+---------+---------+---------+-----------+------------+----------+
```

### Extract and format the extensible panic log into the panic.ips file

In DumpPanic, we will extract this data from the panic log region and format it to be readable. We can group the data according to uuid and sort it with the data_id of the data. An example of the extensible panic log data in the panic.ips file shown below.

```
{
    "ExtensiblePanicLog": {
        "<UUID_1>": [
            {
                "DataID": "0x1"
                "data" : <buffer1>
            },
            {
                "DataID": "0x2"
                "data" : <buffer2>
            }
        ],
        "<UUID_2>": [
            {
                "DataID": "0x1"
                "data" : <buffer1>
            },
            {
                "DataID": "0x2"
                "data" : <buffer2>
            }
        ],
    },
    "SeparateFieldDataID1": "Separate buffer value here 1",
    "SeparateFieldDataID2": "Separate buffer value here 2",
}
```

Notice that there are two fields below ExtensiblePanicLog in the panic.ips example above. If you were to pass the option `EXT_PANICLOG_CREATE_OPTIONS_ADD_SEPARATE_KEY` to the handle create function, DumpPanic would process that handle as seen above, by adding it as a field directly to the panic file instead of including it in the ExtensiblePanicLog field.

### Example code

#### IOKit Example

##### Creating the handle

```c
char uuid_string_1[] = "E2070C7E-A1C3-41DF-ABA4-B9921DACCD87";
bool res;
kern_return_t ret;

uuid_t uuid_1;
uuid_parse(uuid_string_1, uuid_1);

res = IOExtensiblePaniclog::createWithUUID(uuid_1, "Lha ops 1", 1024, EXT_PANICLOG_OPTIONS_NONE, &paniclog_handle_1);
if (res == false) {
    DEBUG_LOG ("Failed to create ext paniclog handle: %d\n", res);
}

DEBUG_LOG("Created panic log handle 1 with UUID: %s\n", uuid_string_1);

char uuid_string_2[] = "28245A8F-04CA-4932-8A38-E6C159FD9C92";
uuid_t uuid_2;
uuid_parse(uuid_string_2, uuid_2);
res = IOExtensiblePaniclog::createWithUUID(uuid_2, "Lha ops 2", 1024, EXT_PANICLOG_OPTIONS_NONE, &paniclog_handle_2);
if (res == false) {
    DEBUG_LOG ("Failed to create ext paniclog handle: %d\n", res);
}

DEBUG_LOG("Created panic log handle 2 with UUID: %s\n", uuid_string_2);
```

##### Inserting the data

```c
DEBUG_LOG ("%s\n", __FUNCTION__);
char buff[1024] = {0};
snprintf(buff, 1024, "HW access Dir: %u Type: %u Address: %llu\n", input->direction, input->type, input->address);

char buff1[1024] = {0};

paniclog_handle_1->insertData(buff, (uint32_t)strlen(buff));
paniclog_handle_1->setActive();

paniclog_handle_2->insertData(input, sizeof(HardwareAccessParameters));
paniclog_handle_2->setActive();
```

#### DriverKit Example

##### Creating the handle

```cpp
OSData *uuid_data = OSData::withBytes(&uuid_3[0], sizeof(uuid_t));
if (!uuid_data) {
    IOLog("Data was not created\n");
    return NULL;
}

OSString *data_id = OSString::withCString("DriverKit OP 1");

ret = IOExtensiblePaniclog::Create(uuid_data, data_id, 64, kIOExtensiblePaniclogOptionsNone, &paniclog_handle_3);
if (ret != kIOReturnSuccess) {
    IOLog("Failed to create paniclog handle 3\n");
    return NULL;
}
IOLog("EXT_PANICLOG: Created panic log handle 3 with UUID: %s\n", uuid_string_3);
```

##### Inserting the data

```cpp
ret = paniclog_handle_3->ClaimBuffer(&addr, &len);
if (ret != kIOReturnSuccess) {
    IOLog("EXT_PANICLOG: Failed to claim buffer. Ret: %x\n", ret);
    return NULL;
}

IOLog("EXT_PANICLOG: Got buffer address %llu, %llu", addr, len);

buff1 = (char *)addr;

IOLog("EXT_PANICLOG: Ignoring write for now");
memcpy(buff1, buff, strlen(buff));

paniclog_handle_3->YieldBuffer((uint32_t)strlen(buff));

paniclog_handle_3->SetActive();
```

# XNU kernel: LLDB macro testing

How to work with bundled unit test framework.

Be careful when touching common framework code. For larger changes, ask the Platform Triage team to
validate that the changes work in their environment before integration.

Unit-test architecture supports two kinds of tests:

- Standalone unit test \
  `tools/lldbmacros/tests/standalone_tests`
- LLDB based unit test \
  `tools/lldbmacros/tests/lldb_tests`

**Standalone** unit tests replace _lldb_ and _lldbwrap_ modules with _MagicMock_
instances. All tests in this location must not depend on LLDB.

**LLDB** unit tests are run from LLDB's python interpreter. It is possible to
access debugger/process/target from such test or invoke LLDB commands. This
way a test can exercise full stack including SBAPI and expression handlers.

### How to run tests

Standalone tests do not need LLDB and can be run with:
```sh
PYTHON=tools/lldbmacros python3 tools/lldbmacros/tests/runtest.py <kernel>
```

To run all tests (including LLDB based ones) a developer has to install
XCode and configure properly Python's path:

```sh
PYTHONPATH="tools/lldbmacros:`xcrun --toolchain ios lldb -P`"xcrun --toolchain ios python3 tools/lldbmacros/tests/runtest.py <kernel>
```

Default runner supports few options:

  * `-v` enables verbose output from unit test framework
  * `-d` enables debug logging and more detailed exception reports
  * `-c <path>` outputus HTML coverage if `coverage` module is installed

### Mocking framework

The goal of the mocking framework is to enhance existing mocking solutions
rather than building completely new framework. A test should still rely on
`unittest.mock` and cover specific needs with additional mocks provided by
this framework.

A test developer has three options how to handle mocking in a test:

* `unittest.mock` that covers general purpose Python mocking.
* `lldbmock.valuemock` designed to mock away `value` class instances.
* `lldbmock.memorymock` designed to provide real object in target's memory.

Examples of usage can be found in: \
    `tools/lldbmacros/tests/lldb_tests/test_examples.py`

#### lldbmock.valuemock

A very simple mocking designed for replacing a `value` class instance or
some similar construct in the code.

The `ValueMock` class parses given `SBType` and recreates recursively whole
hierarchy of `MagicMock` instances. Final result looks like a value class but
it does not implement any value class logic or methods.

It does not perform any extra logic to handle special types like `union`.
A developer has to correctly populate all members that overlap because this
mock treats all such members as unique.

Auto generating mock specification from kernel under test allows checking that
all referenced members do exist in the final binary. Broken reference will
result either in test or tested code failure.

#### lldbmock.memorymock

The goal of memory mock is to provide easy to use interface for a test developer
to describe object in target's memory. From technical perspective this is a data
serializer that reflects memory location and representation of given SBType's
members.

The framework provides two kinds of mocks:

  * `RawMock` that is suitable to place unstructured data into target's memory.
  * `MemoryMock` that mirrors given `SBType` and serializes data into target's
    memory.

# XNU kernel: task ref

Task References
===============

Finding the source of task reference count leaks.

Background
----------

Tasks in XNU are reference counted. When a task is created it starts with two
references - one for the caller and one for the task itself. Over the lifetime
of the task this reference count is modified, for example when a thread is
created it increments the reference count and when it exits that count drops.
When a reference count reaches zero, the task is freed.

To grab a reference:
```c
task_reference()
```

To release a reference:
```c
task_deallocate()
```

One of the big problems seen with task references is that difficult to debug
_leaks_ commonly occur. This happens when a reference is taken but never
released. The task is kept around indefinitely and eventually the system runs
out of a finite resource (for example ASIDs). At this point there is very little
information to determine what code was responsible for the leak.

Task Reference Groups
--------------------

Reference groups are a feature which keep track of statistics (and when
configured backtrace information) for a set of references. Reference groups are
hierarchical. To help with debugging the following task reference group
hierarchy is used:

```
task
   -> task_internal
      -> task_local_internal
   -> task_kernel
      -> task_local_internal
   -> task_mig
      -> task_local_internal
   -> task_external
      -> task_local_external
      -> task_com.apple.security.sandbox
          -> task_com.apple.security.sandbox
      -> task_com.apple.driver.AppleHV
          -> task_com.apple.driver.AppleHV
      ...
```

The `task` group contains a count of all task references in the system. The
first-level groups are static and sub-divide task references based on the
sub-system they come from. `task_external` is used for kext references and each
kext will be dynamically assigned a reference group as needed (if there's
one available). At the bottom level, there's a per-task (local) ref group under
each global group.
The exact hierarchy of task references (specifically what per-task reference
groups are created) changes depending on the 'task_refgrp' boot arg.

Task reference groups can be explored in `lldb` as follows:

```
(lldb) showglobaltaskrefgrps
os_refgrp          name                                           count     retain    release   log
0xffffff801ace9250 task_kernel                                    68        367663    367595    0x0
0xffffff801ace9288 task_internal                                  974       4953      3979      0x0
0xffffff801ace92c0 task_mig                                       0         3670      3670      0x0
0xffffff801ace9218 task_external                                  35        108       73        0x0
0xffffff9369dc7b20 task_com.apple.iokit.IOAcceleratorFamily2      29        77        48        0x0
0xffffff936a3f0a20 task_com.apple.iokit.CoreAnalyticsFamily       1         1         0         0x0
0xffffff936a22cb20 task_com.apple.iokit.EndpointSecurity          0         1         1         0x0
0xffffff936a283f60 task_com.apple.iokit.IOSurface                 5         5         0         0x0
0xffffff936a3f08a0 task_com.apple.security.sandbox                0         24        24        0x0

```

Display a task's reference groups:

```
(lldb) showtaskrefgrps kernel_task
os_refgrp          name                                           count     retain    release   log
0xffffff936a4b9200 task_local_kernel                              1         6         5         0x0
0xffffff936a4b9238 task_local_internal                            132       619       487       0x0
```

The reference group hierarchy for a specific group can be displayed as follows:

```
(lldb) showosrefgrphierarchy 0xffffff936a3f08a0
0xffffff801ace9988 all                                            1121      377740    376619    0x0
0xffffff801ace91e0 task                                           1077      376394    375317    0x0
0xffffff801ace9218 task_external                                  35        108       73        0x0
0xffffff936a3f08a0 task_com.apple.security.sandbox                0         24        24        0x0
```

Reference groups are normally disabled, but task reference group statistics
*are* enabled by default (for `RELEASE` builds, reference groups are not available
at all). Backtrace logging for all groups is disabled, including task reference
groups. To enable backtrace logging and reference group statistics, the `rlog`
boot-arg must be used. Backtrace logging for task reference groups is only
enabled when `rlog` has been set to a suitable value.

For example

To enable statistics for all reference groups and backtrace logging for the
*task_external* reference group in particular:

```
nvram boot-args="rlog=task_external ..."
```

```
(lldb) showglobaltaskrefgrps
os_refgrp          name                                           count     retain    release   log
0xffffff801e0e9250 task_kernel                                    1259      132739    131480    0x0
0xffffff801e0e9218 task_external                                  35        100       65        0xffffffa05b3fc000
0xffffff936d117be0 task_com.apple.iokit.IOAcceleratorFamily2      29        77        48        0x0
0xffffff936db9fa20 task_com.apple.iokit.CoreAnalyticsFamily       1         1         0         0x0
0xffffff936d9dbb20 task_com.apple.iokit.EndpointSecurity          0         1         1         0x0
0xffffff936da324e0 task_com.apple.iokit.IOSurface                 5         5         0         0x0
0xffffff936db9f8a0 task_com.apple.security.sandbox                0         16        16        0x0

(lldb) showbtlogrecords 0xffffffa05b3fc000
-------- OP 1 Stack Index 0 with active refs 1 of 165 --------
0xffffff801da7c1cb <kernel.development`ref_log_op at refcnt.c:107>
0xffffff801d27c35d <kernel.development`task_reference_grp at task_ref.c:274>
0xffffff801ecc014e <EndpointSecurity`VMMap::taskSelf()>
0xffffff801eccc845 <EndpointSecurity`EndpointSecurityClient::create(ScopedPointer<MachSendWrapper> const&, proc*, ScopedPointer<EndpointSecurityExternalClient> const&, es_client_config_t const&)>
...
```

# XNU kernel: Intel:

XNU hibernation
===============

Suspending the entire system state to RAM.

Goal
----

This document discusses the design and implementation of XNU hibernation. The
reader is assumed to generally understand how standard suspend to RAM (S2R)
works in XNU; a detailed discussion of S2R is beyond the scope of this
discussion.

Vocabulary
----------

* Polled I/O : a mode of operation supported by I/O drivers (primarily storage
               devices) where operations may be conducted from a single-threaded
               context with interrupts disabled
* S2R        : Suspend to RAM (aka sleep)
* WKdm       : Wilson-Kaplan direct mapped compression

Background
----------

In order to prolong battery life, XNU supports suspending/powering off various
devices and preserving the state of those devices in memory. This feature is
referred to as suspend to RAM (S2R). In this mode, IOKit delivers a number of
notifications to IOServices to allow them to participate in S2R.

What is hibernation?
--------------------

Hibernation is a feature built on the foundation of S2R. However, while S2R
preserves state in memory (which must therefore remain powered), hibernation
preserves contents to persistent storage (the disk) and then completely powers
the system off.

Hibernation entry
-----------------

During hibernation, XNU invokes essentially the normal S2R machinery, but with a
few hibernation-specific differences:

* PMRootDomain calls `IOHibernateSystemSleep()` before system sleep (devices
  awake, normal execution context).
* `IOHibernateSystemSleep()` opens the hibernation file (or partition) at the
  BSD level, grabs its extents and searches for a polling driver willing to work
  with that IOMedia.
* The BSD code makes an ioctl to the storage driver to get the partition base
  offset to the disk, and other ioctls to get the transfer constraints.
* If successful, the file is written to make sure it's initially not bootable
  (in case of later failure) and the `boot-image` nvram variable is set to point
  to the first block of the file. (has to be done here because writing to nvram
  may block, so we have to do this before preemption is disabled).
* `hibernate_page_list_allocate()` is called to allocate page bitmaps for all
  DRAM.
  - The hibernation code represents every page of physical memory in page
    bitmaps of type `hibernate_bitmap_t`. There is one page bitmap per range of
    memory, with a bit to represent each page in that range; these page bitmaps
    are in turn stored in a `hibernate_page_list_t`. The page bitmaps are used
    to represent, for each page, whether preservation of that page is necessary.
  - On ARM64, `secure_hmac_get_io_ranges()` is called to get a list of the I/O
    regions that need to be included in the hibernation image (for example, the
    GPU UAT handoff region). These I/O regions are typically DRAM regions carved
    out by iBoot that exist outside of kernel-managed memory. A page bitmap is
    allocated for each one of these ranges (as well as a single bitmap for the
    kernel-managed DRAM memory).
* `hibernate_processor_setup()` is called to set up some platform-specific state
  needed in the hibernation image header. `hibernate_processor_setup()` also
  sets a flag in the boot processor's `cpu_data_t` to indicate that hibernation
  is in progress on this CPU.
* At this point, `gIOHibernateState` is set to the value
  `kIOHibernateStateHibernating`.
* Regular sleep progresses; some drivers may inspect the root domain property
  `kIOHibernateStateKey` to modify behavior. The platform drivers save state to
  memory as usual, but any drivers required for hibernation I/O are left in a
  state such that polled I/Os can be issued.
* By the time regular sleep has completed, all CPUs but the boot CPU have been
  halted, and we are running on the boot CPU's idle thread in the shutdown
  context, with preemption disabled.
* Eventually the platform calls `hibernate_write_image()` in the shutdown
  context on the last cpu, at which point memory is ready to be saved. This call
  is made from `acpi_hibernate()` on Intel and from `ml_arm_sleep()` on ARM64.
* `hibernate_write_image()` runs in the shutdown context, where no blocking is
  permitted because preemption is disabled. `hibernate_write_image()` calls
  `hibernate_page_list_setall()` to get the page bitmaps of DRAM that need to be
  saved.
* All pages are assumed to be saved (as part of the wired image) unless
  explicitly subtracted by `hibernate_page_list_setall()`.
  `hibernate_page_list_setall()` calls `hibernate_page_list_setall_machine()` to
  make platform-specific amendments to the page bitmaps.
* `hibernate_write_image()` writes the image header and extents list. The header
  includes the second file extent so that only the header block is needed to
  read the file, regardless of the underlying filesystem.
  - The extents list describes the file's layout on disk. This block list makes
    it possible for the platform booter to read the hibernation file from disk
    without having to understand the underlying filesystem.
* Some sections of memory are written directly (and uncompressed) to the image.
  These are the portions of XNU itself that are required during hibernation
  resume, as well as some other data that is required by the platform booter.
  - On Intel, the `__HIB` segment is written to the hibernation image.
  - On ARM64, because of ctrr/ktrr, a single `__HIB` segment isn't possible.
    Instead, a number of sections of the kernel are written:
    `__TEXT_EXEC,__hib_text`, `__DATA,__hib_data`, and
    `__DATA_CONST,__hib_const`. The `__PPL` segment is also stored to the image
    so that the PPL hmac driver can be used during hibernation resume. Certain
    other pieces of memory must also be written unmodified to the hibernation
    image for use by iBoot. Those pieces are described in the device tree so
    that XNU doesn't need to know the details.
    `secure_hmac_fetch_hibseg_and_info()` is used to determine the set of memory
    regions to be stored in this phase. This routine also calculates an HMAC
    that can be used by the booter to validate this content.
* The portions of XNU (code and data) that are stored directly to the
  hibernation image should be entirely self-contained; these are the only
  portions of XNU that are available during resume to decompress the image.
* Some additional pages are removed from the page bitmaps; these include various
  temporary buffers used for hibernation.
* The page bitmaps are written to the image.
* More areas are removed from the page bitmaps (after they have been written to
  the image); these include the pages already stored directly to the image, as
  well as the stack that hibernation resume will run on.
  `hibernate_page_list_set_volatile()` is invoked to make platform-specific
  amendments to the page bitmaps.
* Each wired page is compressed and written and then each non-wired page.
  Compression and disk writes can occur in parallel if the polled mode I/O
  driver supports this.
  - On ARM64, `secure_hmac_update_and_compress_page()` is called for each page
    included in the image so that the PPL can compute an HMAC of the hibernation
    payload.
* The image header records the values of `mach_absolute_time()` and
  `mach_continuous_time()` close to the end of `hibernate_write_image()`. These
  values can be used to fix up the offets applied to the hardware clock after
  hibernation exit.
* The image header is finalized.
  - On ARM64, `secure_hmac_final()` is called to compute the HMAC of the
    hibernation payload. There are actually two separate HMACs computed, one for
    the wired pages and one for the non-wired pages. These HMACs are stored in
    the image header.
  - On ARM64, `secure_hmac_fetch_rorgn_sha()` and `secure_hmac_fetch_rorgn_hmac()` are
    called to obtain the SHA256 and HMAC of the read-only region. They were
    calculated on cold boot. They are stored in the image header.
    This is described in more detail in the "Security details" section of this
    document.
  - On ARM64, `secure_hmac_finalize_image()` is called to compute the HMAC of the
    header of the image. This is described in more detail in the "Security
    details" section of this document.
* The image header is written to the start of the file and the polling driver
  closed.
* The machine powers down.
  - On Intel, depending on power settings, the system could sleep instead at
    this point. This allows for "safe sleep" where RAM remains powered until the
    user wakes the system or the battery dies.
  - On ARM64, we do not support this mode because hibernation is intended to
    only be invoked on a critical battery event.

Hibernation exit
----------------

* The platform booter sees the `boot-image` nvram variable containing the device
  and block number of the image, reads the header, and if the signature is
  correct proceeds. The `boot-image` variable is cleared.
  - On ARM64, iBoot takes the read-only region SHA256 value from the image
    header and calculates an HMAC. It then compares the HMAC against the
    value stored in the image header. If they do not match, iBoot panics.
* The platform booter reads the portion of the image used for wired pages, to
  memory. Its assumed this will fit in memory in its entirety. The image is
  decrypted (either transparently by ANS or in software, depending on platform
  support). The platform booter is not expected to decompress any of the
  payload; that is the kernel's responsibility.
* The platform booter copies the portions of XNU that were previously saved to
  the image back to their original physical addresses in memory.
* The platform booter invokes `hibernate_machine_entrypoint()`, passing in the
  location of the image in memory. Translation is off. Only code and data that
  was mapped by the booter is safe to call, since all the other wired pages are
  still compressed in the image.
  - On Intel, `hibernate_machine_entrypoint()` sets up a simple temporary page
    table; this page table will later be modified as necessary while pages are
    being restored.
  - On ARM64, `hibernate_machine_entrypoint()` sets up a temporary page table
    such that all of the required XNU code pages are executable, all data pages
    are readable/writable as necessary, and all of the rest of memory is mapped
    such that it can be written to during restore. Some device registers also
    have to be mapped to support serial logging and using the hmac block.
* Any pages occupied by the raw image are removed from from the page bitmaps.
  - On Intel, this is done in `hibernate_kernel_entrypoint()`.
  - On ARM64, we have to do this from `hibernate_machine_entrypoint()` because
    we borrow free pages (as indicated by the page bitmaps) to store the
    temporary page table.
* `hibernate_machine_entrypoint()` calls `hibernate_kernel_entrypoint()`.
* `hibernate_kernel_entrypoint()` uses the page bitmaps to determine which pages
  can be uncompressed from the wired image directly to their final location. Any
  pages that conflict with the image itself are copied to interim scratch space.
* After all of the image has been parsed, the pages that were temporarily copied
  to scratch are uncompressed to their final location, overwriting pages in the
  wired image.
  - `hibernate_restore_phys_page()` is used to actually copy pages to their
    final location.
* At this point, `gIOHibernateState` is set to
  `kIOHibernateStateWakingFromHibernate`.
* `pal_hib_patchup()` is called to perform platform-specific post-resume fixups
  - On Intel, `pal_hib_patchup()` is a no-op.
  - On ARM64, `pal_hib_patchup()` is responsible for validating the HMAC of the
    wired pages. `pal_hib_patchup()` also fixes up other state (such as some
    PPL-related context).
* After all of the wired pages have been restored, a wake from sleep is
  simulated.
  - On Intel, `hibernate_kernel_entrypoint()` calls `acpi_wake_prot_entry()`.
  - On ARM64, `hibernate_kernel_entrypoint()` returns to
    `hibernate_machine_entrypoint()`, which then jumps to `reset_vector`.
* The kernel proceeds on essentially a normal S2R wake, with some
  hibernation-specific changes.
  - On ARM64, an important difference is that a normal S2R wake on some
    platforms will run through the reconfig engine, whereas a hibernate wake
    cannot invoke the reconfig engine and must emulate some of the reconfig
    sequence on the AP.
  - On ARM64, some further fixup is done in `arm_init_cpu()`.
     + `wake_abstime` needs to be restored to the last absolute time captured
       during hibernation entry. This is necessary because during normal S2R,
       `wake_abstime` is captured too early; later calls to
       `mach_absolute_time()` in the hibernation entry path cause the
       `s_last_absolute_time` test to fail if we don't do this fixup.
     + `hwclock_conttime_offset` is set to the `hwClockOffset` value that iBoot
       computed. This is necessary since `ml_get_hwclock()` does not tick across
       hibernation but `mach_continuous_time()` is expected to.
     + The boot CPU's idle thread preemption_count also has to be fixed up. This
       is necessary because the page containing preemption_count is captured
       when the count is set to 1 (since the page is captured from within the
       PPL).
* After the platform CPU init code is called, `hibernate_machine_init()` is
  called to restore the rest of memory, using the polled mode driver, before
  other threads can run or any devices are turned on. This split of wired vs.
  non-wired pages reduces the memory usage for the platform booter, and allows
  decompression in parallel with disk reads for the non-wired pages.
* The polling driver is closed down and regular wake proceeds.
* When the kernel calls IOKit to wake (normal execution context)
  `hibernate_teardown()` is called to release any memory.
* The hibernation file is closed via BSD.

Hibernation file management
---------------------------

powerd in userspace is responsible for managing the lifecycle of the hibernation
file. The details of this lifecycle are beyond the scope of this document, but
essentially, it gets created and its space is preallocated by powerd the first
time the system hibernates. powerd can also grow the file as necessary.

Security details
----------------

* The hibernation image is encrypted with a key obtained from the APFS
  `APFSMEDIA_GETHIBERKEY` platform function.

#### ARM64:

* The hibernation image is encrypted with a key obtained from the SEP. The
  details for how this key is derived and used are beyond the scope of this
  document, but are documented in detail in the AppleSEPOS project
  (doc/SecureHibernation).
* Various portions of the hibernation image have HMACs calculated over them. All
  HMACs are calculated by the PPL. The exact scheme for computing these HMACs is
  documented in more detail in ppl_hib.c, but the HMACs that are calculated are:
  - `imageHeaderHMAC` is an HMAC of the header of the image, up to
    `imageHeaderHMACSize`. However, because of the order that data is written
    (the header is the last thing actually written), the HMAC is actually
    calculated as `HMAC(SHA([data after header up to imageHeaderHMACSize],
    [header]))`.
  - `handoffHMAC` is an HMAC of the `IOHibernateHandoff` data passed from iBoot
    to XNU
  - `image1PagesHMAC` is an HMAC of the wired pages that were stored to the
    hibernation image
  - `image2PagesHMAC` is an HMAC of the non-wired pages that were stored to the
    hibernation image
* The PPL hibernation driver also keeps track of every PPL-owned page being
  hashed (both kernel-managed memory and I/O memory owned by the PPL). This will
  be double-checked in `secure_hmac_finalize_image()` to ensure that all PPL-owned
  memory is included in the hibernation image. Any missing pages will panic the
  system as the absence of PPL pages in the image could be a security risk (and
  surely a bug).
* During early boot, `secure_hmac_compute_rorgn_hmac()` is used to measure the
  entirety of the rorgn. On hibernation resume, the same function is invoked to
  verify that the rorgn matches its original contents.
  - Only the SHA256 of the rorgn is compared on resume. The SIO HMAC key1, used
    to compute this HMAC, is invalidated by iBoot on the resume path after it
    verifies the HMAC. See rdar://75750348 (xnu should store the SHA of the
    read-only region along with the hash in memory for iBoot to validate on
    hibernate resume).

# XNU kernel: General Principles

XNU startup sequence
====================

Adding code to run during early boot.

XNU Startup sequence is driven by the `<kern/startup.h>` module.

The startup sequence is made of individual subsystems (the `STARTUP_SUB_*`
values of the `startup_subsystem_id_t` type) that get initialized in sequence.

A subsystem can use ranks to order the various initializers that make up its
initialization sequence. Usage of ranks is custom to each subsystem and must be
documented in this file.

The subsystem module will basically run hooks in that order:

```
for (subsystem 0 -> N) {
  for (rank 0 -> N) {
    // run in no particular order for a given rank in the given subsystem
    init(subsystem, rank);
  }
}
```

#### Extending the startup sequence

When extending the startup sequence:

1. add a new value to the `startup_subsystem_id_t` enum in the right order
2. document what services this phase provides, and how it uses ranks in this
   file.

When hooking with a given subsystem, consult this documentation to use the
proper rank for your callback.

If a new rank needs to be used, update this documentation in the proper section.

---------------------------------------------------------------------------------

`STARTUP_SUB_TUNABLES`
----------------------

#### Description

Initializes various globals that alter the behavior of the kernel, lookup
tables, ... Available hooks are:

- `TUNABLES`: parses a boot arg into a global that will become read-only at
  lockdown time,
- `TUNABLE_WRITEABLE`: same as `TUNABLE` but the global will not be locked down.

#### Rank usage

- Rank 1:
  - All uses of `TUNABLE`, `TUNABLE_WRITEABLE`
  - CSR configuration from DeviceTree or boot-args
  - CTRR configuration from DeviceTree
  - SMR initialization
- Middle: globals that require complex initialization (e.g. SFI classes).

`STARTUP_SUB_TIMEOUTS`
----------------------

### Description

Initializes machine timeouts, which are device-tree/boot-args
configurable timeouts for low level machine code.

See the comments for the MACHINE_TIMEOUT macro on how they are used in
detail.

- Rank 1: `MACHINE_TIMEOUT` specifications.
- Rank 2: `ml_io_timeouts_init` for scheduler hygiene.
- Middle: Global lock timeouts that are derived from machine timeouts.

`STARTUP_SUB_LOCKS`
-------------------

#### Description

Initializes early locks that do not require any memory allocations to be
initialized. Available hooks are:

- `LCK_GRP_DECLARE*`: automatically initialized lock groups,
- `LCK_ATTR_DECLARE`: automatically initialized lock attributes,
- `LCK_SPIN_DECLARE*`: automatically initialized spinlocks,
- `LCK_RW_DECLARE`: automatically initialized reader/writer lock,
- `LCK_MTX_DECLARE`: automatically initialized mutex,
- `SIMPLE_LOCK_DECLARE*`: automatically initialized simple locks.

#### Rank usage

- Rank 1: Initializes the module (`lck_mod_init`),
- Rank 2: `LCK_ATTR_DECLARE`, `LCK_GRP_DECLARE*`
- Rank 3: compact lock group table init
- Rank 4: `LCK_SPIN_DECLARE*`, `LCK_MTX_DECLARE*`,
  `LCK_RW_DECLARE`, `SIMPLE_LOCK_DECLARE*`.

`STARTUP_SUB_KPRINTF`
---------------------

#### Description

Initializes the kprintf subsystem.

#### Rank usage

- Rank 1: calls the module initializer (`PE_init_kprintf`).

`STARTUP_SUB_PMAP_STEAL`
------------------------

#### Description

Allows for subsystems to steal early memory.

#### Rank usage

- First rank:
  - `cpu_data_startup_init`: Allocate per-CPU memory that needs to be accessible with MMU disabled
  - `socd_client_init`: Steal memory for SoC diagnostics
  - `vm_map_steal_memory`: Allocate bootstrap VM maps prior to the zone allocator coming up

- Last rank:
  - `init_ecc_bad_pages`: Exclude frames detected as bad from frame allocator

`STARTUP_SUB_KMEM`
------------------

#### Description

Denotes that `kmem_alloc` is now usable.

#### Rank usage

- First rank:
  - `zone_set_map_sizes`: Select physical limits for zone map
  - `vm_compressor_set_size`: Reserve VA for the compressor submap

- Rank 2:
  - `kmem_range_startup_init`: Initialize data structures associated wiht ranges registered via
    the `KMEM_RANGE_REGISTER_[STATIC|DYNAMIC]` mechanisms.

- Rank 3:
  - `kmem_range_init`: Shuffle and initialize ranges that have been registered up to now

- Last rank:
  - `io_map_init`: Creates an early `kernel_map` carve-out for mapping memory shared with devices

`STARTUP_SUB_ZALLOC`
--------------------

#### Description

Initializes the zone allocator.

- `ZONE_DEFINE`, `ZONE_INIT`: automatically initialized permanent zones.
- `ZONE_VIEW_DEFINE`, `KALLOC_HEAP_DEFINE`: zone and kalloc heap views.

#### Rank usage

- Rank 1: `zone_init`: setup the zone subsystem, this allows for the already
  created VM/pmap zones to become dynamic.

- Rank 2: `vm_page_module_init`: create the "vm pages" zone.
  The `vm_page_zone` must be created prior to `kalloc_init`; that routine can
  trigger `zalloc()`s (for e.g. mutex statistic structure initialization).

  The `vm_page_zone` must exist to satisfy fictitious page allocations
  (which are used for guard pages by the guard mode zone allocator).

- Rank 3: Initialize kalloc.

- Rank 4: Handle `ZONE_DEFINE` and `ZONE_INIT`.

- Middle:   zone and kalloc heaps (`ZONE_VIEW_DEFINE`, `KALLOC_HEAP_DEFINE`).

`STARTUP_SUB_KTRACE`
--------------------

#### Description

Initializes kdebug and kperf and starts tracing if requested with boot-args.

#### Rank usage

N/A.

`STARTUP_SUB_PERCPU`
--------------------

#### Description

Initializes the percpu subsystem.

#### Rank usage

Rank 1: allocates the percpu memory, `percpu_foreach_base` and `percpu_foreach`
        become usable.

Rank 2: sets up static percpu counters.

#### Rank usage

- Rank 1: `LCK_MTX_DECLARE`.

`STARTUP_SUB_CODESIGNING`
-------------------------

#### Description

Initializes the codesigning subsystem.

#### Rank usage

- Rank 1: calls the module initializer (`cs_init`).

`STARTUP_SUB_OSLOG`
-------------------

#### Description

Initializes the `os_log` facilities.

#### Rank usage

- Rank 1: Calls the module initializer (`oslog_init`).

`STARTUP_SUB_MACH_IPC`
----------------------

#### Description

Initializes the Mach IPC subsystem.

#### Rank usage

- Rank 1: Initializes IPC submodule globals (ipc tables, voucher hashes, ...)
- Rank last: Final IPC initialization.

`STARTUP_SUB_THREAD_CALL`
-------------------------

#### Description

Initializes the Thread call subsystem (and dependent subsystems).

#### Rank usage

- Rank 1: Initiailizes the thread call subsystem
- Rank Middle: Initialize modules needing thread calls

`STARTUP_SUB_SYSCTL`
--------------------

#### Description

Initializes the sysctl kernel subsystem

#### Rank usage

- Rank 1: automatic `SYSCTL_NODE` registration.
- Rank 2: automatic `SYSCTL_OID` registration.
- Middle: other manual early registrations.
- Last: registrations of dummy nodes in the constant nodes to allow extension.

`STARTUP_SUB_EARLY_BOOT`
------------------------

#### Description

Denotes that subsystems that expect to operate with
interrupts or preemption enabled may begin enforcement.

#### Rank usage

- Rank 1: Initialize some BSD globals
- Middle: Initialize some early BSD subsystems and tightbeam runtime

`STARTUP_SUB_EXCLAVES`
------------------------

#### Description

Early exclaves initialization.

#### Rank usage

- Rank 1: Determine run-time support for exclaves

`STARTUP_SUB_LOCKDOWN`
----------------------

#### Description

Denotes that the kernel is locking down, this phase should never be hooked.
When the kernel locks down:

- data marked `__startup_data` or `__startup_const`, and code marked
  `__startup_func`, is unmapped;
- data marked `__security_const_late` or `SECURITY_READ_ONLY_LATE` becomes
  read-only.

#### Rank usage

N/A.

# XNU kernel: Anatomy of a Mach Port Guard Exception

Mach Port Guard exceptions
==========================

Mach Port Guard exceptions are used to denote various misuses of Mach IPC.
This document covers their meaning, as well as hints on how to debug issues.

Mach Port Guard Exception is delivered via a Mach exception. These constructs
are described in the `<kern/exc_guard.h>` header:

```
/*
 * Mach port guards use the exception codes like this:
 *
 * code:
 * +-----------------------------+----------------+-----------------+
 * |[63:61] GUARD_TYPE_MACH_PORT | [60:32] flavor | [31:0] target   |
 * +-----------------------------+----------------+-----------------+
 *
 * subcode:
 * +----------------------------------------------------------------+
 * |[63:0] payload                                                  |
 * +----------------------------------------------------------------+
 */

#define GUARD_TYPE_MACH_PORT    0x1      /* guarded mach port */
```

This description is mostly useful to implementors of a Mach exception handler,
most clients will instead receive a crash log where ReportCrash tried its best
to decode the message above, however sometimes it lags behind the introduction
of new guards, and this document helps decoding the matrix.

A properly decoded crashlog will contain information like this:

```
Exception Type: EXC_GUARD (SIGKILL)
Exception Subtype: GUARD_TYPE_MACH_PORT
Exception Message: INVALID_NAME on mach port 9987 (guarded with 0x0000000000000000)
Exception Codes: 0x0000000000002703, 0x0000000000000000
Termination Reason: GUARD 2305845208236959491
```

However, in some cases, the decoding is partial and one needs to decode
these by hand. In all cases, ReportCrash will always recognize Mach Port Guards,
and the `Exception Codes` and `Termination Reason` are the lines we need,
in terms of the kernel defined fields, they follow this template:

```
Exception Codes: $(code.target), $(subcode.payload)
Termination Reason: GUARD $(code)
```

When applying it to the example above, we can see that:

- the code is `2305845208236959491 == 0x2000020000002703` which decodes into
  `{ guard_type: GUARD_TYPE_MACH_PORT, flavor: 0x200, target: 0x2703 }`
- the payload is `0`.

### Typical Mach Port bugs, and how to reason about them

In this section, we will describe the most common cases of Mach IPC issues
that are reported by Mach Port Guard exceptions, and how to reason about them.

#### Port right mismanagement

This is by far the most common source of issues with Mach IPC. Unlike file
descriptors which have a really simple lifecycle (you destroy them with
`close()`), Mach ports have several associated rights that must be managed
properly.

Port right mismanagement usually happens when some subsystem has a dangling
reference to a Mach port name that it has already destroyed, and keeps using it.
This is the analogous to a use-after-free for allocated memory.

The most common sources of issues are:

- confusions in accounting of the receive right and send rights, due to the
  arcane `mach_port_mod_refs` API being misused. We recommend using
  `mach_port_destruct()` for receive rights, and `mach_port_deallocate()`
  for send or send-once rights.

- dangling port names: the port name management was correct, but the reference
  to the port wasn't reset to `MACH_PORT_NULL`, leading to eventual over-releases.

- threading safety related issues where the port management isn't properly
  synchronized.

### List of fatal Mach Port Guard Exceptions

Some of the exceptions are always fatal (hitting them will cause the process to
be terminated) regardless of the process kind.

#### kGUARD_EXC_DESTROY 0x00000001

- **ReportCrash Name**: DESTROY,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: the correct value of the context guarding the Mach Port.

This exception is thrown when a guarded receive right is being destroyed
with an incorrect or missing context presented by the caller.

Receive rights can be guarded with a caller chosen context via mechanisms such
as:

- `mach_port_guard()` being called,
- the right being made using the `MPO_CONTEXT_AS_GUARD` flag of
  `mach_port_construct()`,
- the usage of a guarded port descriptor in a Mach message.

Examples of such ports are the receive rights used for XPC Connections,
hitting such a bug usually is a sign of port right mismanagement.

#### kGUARD_EXC_MOD_REFS 0x00000002

- **ReportCrash Name**: `OVER_DEALLOC` or `MOD_REFS`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**:
   - `0x0100000000000000`: a `deallocate` function,
   - `0x0200000000000000`: a `destroy` function,
   - `0x0300000000000000`: via the side effect of a message send (port copyin).

This exception is thrown when the last send right of a pinned mach port is being
destroyed. Pinned ports must never have a send right count going to zero in a
given IPC space.

Examples of such ports are thread and task control ports.  This is usually a
sign of port-right mismanagement.

#### kGUARD_EXC_INVALID_OPTIONS 0x00000003

- **ReportCrash Name**: `INVALID_OPTIONS`,
- **Target meaning**: the message ID of a rejected message via the legacy
  `mach_msg_trap()` or zero,
- **Payload meaning**: the kernel sanitized (see `ipc_current_user_policy()`)
  for the rejected `mach_msg2()` call.

There are several policies dictating the shape of options passed to calls of the
`mach_msg()` family. These correspond to programming mistakes.

#### kGUARD_EXC_SET_CONTEXT 0x00000004

- **ReportCrash Name**: `SET_CONTEXT`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: the value of the context guarding the Mach Port.

This exception is thrown when `mach_port_set_context()` or
`mach_port_swap_guard()` is used against a Mach Port using a strict guard (a
Mach Port constructed with the `MPO_STRICT | MPO_CONTEXT_AS_GUARD` flags).

Examples of such ports are the client-side receive right for XPC connections.
This is usually a sign of port right mismanagement.

#### kGUARD_EXC_THREAD_SET_STATE 0x00000005

- **ReportCrash Name**: N/A,
- **Target meaning**: exception flavor,
- **Payload meaning**:
  - `0x0100000000000000`: tss called from userspace exception handler,
  - `0x0200000000000000`: tss with flavor that modifies cpu registers,
  - `0x0300000000000000`: tss called from fatal PAC exception.

This exception is thrown when a process is trying to use the
`thread_set_state()` interface, or any interface leading to it (such as trying
to change thread state via replying to a Mach exception message), and that this
is disallowed by policy for this process.

#### kGUARD_EXC_EXCEPTION_BEHAVIOR_ENFORCE 0x00000006

- **ReportCrash Name**: N/A,
- **Target meaning**: the new exception behavior,
- **Payload meaning**: the exception mask.

This exception is thrown when a process is trying to register an exception port
for a behavior not using a task identity port, and that this is disallowed by
policy for this process.

#### kGUARD_EXC_SERVICE_PORT_VIOLATION_FATAL 0x00000007

- **ReportCrash Name**: N/A,
- **Target meaning**: the type of service port defense violation,
- **Payload meaning**: violator port name if we have it, zero otherwise.

This exception is thrown when the `service_port_defense_enabled` bootarg is set and a
process violates service port defense policy, which includes copyin a service port receive
right from process other than launchd, arming pd notification on a service port if the
process is not launchd, and setting a service port as exception port.

#### kGUARD_EXC_UNGUARDED 0x00000008

- **ReportCrash Name**: UNGUARDED,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: always zero.

This exception is thrown when a process is trying to perform an operation (such
as `mach_port_unguard()` on a port that isn't guarded.

This is usually a sign of port right mismanagement.

#### kGUARD_EXC_KOBJECT_REPLY_PORT_SEMANTICS 0x00000009

- **ReportCrash Name**: KOBJECT\_REPLY\_PORT\_SEMANTICS,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: always zero.

This exception is thrown when a hardened process is trying to send a message
to a kobject port without using an `IOT_REPLY_PORT` to receive the reply.

#### kGUARD_EXC_REQUIRE_REPLY_PORT_SEMANTICS 0x0000000a

- **ReportCrash Name**: `REQUIRE_REPLY_PORT_SEMANTICS`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: 1 if the port is a bootstrap port, 0 otherwise.

This exception is thrown when a caller is violating the reply port semantics in
a process where this is disallowed by policy. This is used to gather telemetry
around violators pending enforcement in a future release.

This is usually a sign of a programming mistake (violation of the reply port
semantics rules).

#### kGUARD_EXC_INCORRECT_GUARD 0x00000010

- **ReportCrash Name**: `INCORRECT_GUARD`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: the value of the context guarding the Mach Port.

This exception is thrown when a process is attemtping a guarded operation but
passed a context to the call that doesn't match the context actually guarding
this port.

This is usually a sign of port right mismanagement.

#### kGUARD_EXC_IMMOVABLE 0x00000020

- **ReportCrash Name**: `ILLEGAL_MOVE`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: (target port type << 32) | disposition.

This exception is thrown when a process is attempting to move a port right,
and this has been disallowed by policy for this port type and process.

This is usually a programming mistake (or legacy code that hasn't been updated
to the most recent Mach IPC policies).

#### kGUARD_EXC_STRICT_REPLY 0x00000040

This exception is thrown for reply port semantics mistakes, if the
`enforce_strict_reply` boot-arg is set.  As this is not a default config at this
point, and that this is likely going to be phased out in favor of tracking reply
ports at the port type level, this is left mostly undocumented on purpose.

#### kGUARD_EXC_INVALID_NOTIFICATION_REQ 0x00000041

- **ReportCrash Name**: INVALID\_NOTIFICATION\_REQ,
- **Target meaning**: IOT_ port type that you are trying to arm the notification on
- **Payload meaning**: The type of notification you were registering for

This exception is thrown when a process is trying to arm a notification
on a port type that disallows such requests.

#### kGUARD_EXC_INVALID_MPO_ENTITLEMENT 0x00000042

- **ReportCrash Name**: `INVALID_MPO_ENTITLEMENT`,
- **Target meaning**: The `mpo_flags_t` that were passed into `mach_port_construct`

This exception is thrown when you try to construct a mach port type that is disallowed
for your process based on entitlements.

#### kGUARD_EXC_DESCRIPTOR_VIOLATION 0x00000043

- **ReportCrash Name**: `DESCRIPTOR_VIOLATION`,
- **Target meaning**: The IPC space policy.
- **Payload meaning**:
   - `(violation_type << 56) | aux` : the violation's type, among with associated metadata

This exception is thrown when a process attempts to violate any
Mach message descriptor policies.

#### kGUARD_EXC_MSG_FILTERED 0x00000080

- **ReportCrash Name**: `MSG_FILTERED`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: the message ID of the filtered message.

This exception is thrown when a process is not allowed to send the specified
message due to sandboxing, and that a hard failure has been requested by either
the client or the Sandbox.

### List of optionally fatal Mach Port Guard Exceptions

Some of the exceptions are optionally fatal. Hitting them will only terminate
the process when it is opted for a hardened Mach IPC environment. Such processes
are:

- platform binaries,
- processes with a browser entitlement (`com.apple.developer.web-browser-engine.*`).

The `task_exc_guard_default` boot-arg can be used to change these defaults.

Note: using the `amfi=-1` or similar boot-args will make all processes appear to
be platform binaries, which in turn will turn a lot of bugs in 3p software into
hard crashes. Most notably at this time, electron apps cause several guard
exceptions in the Mach IPC and VM world. This is not a supported configuration.

#### kGUARD_EXC_INVALID_RIGHT 0x00000100

- **ReportCrash Name**: `INVALID_RIGHT`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**:
   - `0x01 << 56`                              : `ipc_port_translate_receive` failed,
   - `(0x02 << 56) | (right << 32) | ie_bits`  : `ipc_right_delta` failed,
   - `(0x03 << 56) | ie_bits`                  : `ipc_right_destruct` failed,
   - `(0x04 << 56) | (reason << 32) | ie_bits` : `ipc_right_copyin` failed,
   - `(0x05 << 56) | ie_bits`                  : `ipc_right_dealloc` failed,
   - `(0x06 << 56) | (otype << 32) | io_type`  : `ipc_right_deallocate_kernel` failed,
   - `(0x07 << 56) | ie_bits`                  : invalid port in `ipc_object_translate_port_pset`,
   - `(0x08 << 56) | ie_bits`                  : invalid pset in `ipc_object_translate_port_pset`.

This exception is thrown when an operation is targetting a port which rights do
not match the caller's expectations. Examples of such mistakes are:

- performing an operation expecting a port-set name, but passing a port name
  instead,
- trying to receive a message and not owning the receive right for it.

These correspond to cases leading to the `KERN_INVALID_RIGHT` or
`KERN_INVALID_CAPABILITY` error codes of most Mach IPC interfaces.

This is usually a sign of port right mismanagement.

#### kGUARD_EXC_INVALID_NAME 0x00000200

- **ReportCrash Name**: `INVALID_NAME`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: always zero.

This exception is thrown when an operation is targetting a name for which
the caller holds no right.

These correspond to cases leading to the `KERN_INVALID_NAME` error code of most
Mach IPC interfaces.

This is usually a sign of port right mismanagement.

#### kGUARD_EXC_INVALID_VALUE 0x00000400

- **ReportCrash Name**: `INVALID_VALUE`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**:
   - `(0x01 << 56) | (type << 32)  | size`                     : invalid trailer in `mach_port_peek`,
   - `(0x02 << 56) | (right << 32) | (delta << 16) | ie_bits`  : `ipc_right_delta` failed,
   - `(0x03 << 56) | (srdelta << 32) | ie_bits`                : `ipc_right_destruct` failed,

This exception is thrown when:

- the caller is trying to apply a delta to the number of send rights of a port
  name, and this would overflow the send right count, which is usually a sign of
  port right mismanagement,

- the trailer related arguments to `mach_port_peek()` are invalid, which is
  typicaly a programming mistake.

These correspond to cases leading to the `KERN_INVALID_VALUE` error code of most
Mach IPC interfaces.

#### kGUARD_EXC_INVALID_ARGUMENT 0x00000800

- **ReportCrash Name**: `INVALID_ARGUMENT`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: the correct value of the context guarding the Mach Port.

This exception is thrown when a caller is trying to guard an already guarded
port. This should really have been named `kGUARD_EXC_ALREADY_GUARDED`.

This is usually a sign of port right mismanagement.

#### kGUARD_EXC_KERN_FAILURE 0x00004000

- **ReportCrash Name**: `KERN_FAILURE`,
- **Target meaning**: always zero,
- **Payload meaning**:
   - `0x0100000000000000`: task other than launchd arm pd on service ports,
   - `0x0200000000000000`: not using IOT_NOTIFICATION_PORT for pd notification,
   - `0x0300000000000000`: notification port not owned by launchd,
   - `0x0400000000000000`: register multiple pd notification.

This exception is thrown when a caller is trying to request a port-destroyed
notification that is disallowed by system policy.  This should really have been
named `kGUARD_EXC_INVALID_PDREQUEST`.

This is usually a sign of port right mismanagement.

#### kGUARD_EXC_SEND_INVALID_REPLY 0x00010000

- **ReportCrash Name**: `SEND_INVALID_REPLY`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: (reply port ie bits << 32) | disposition.

This exception is thrown when a caller is trying to send a message whose reply
port (the `msgh_local_port` field of a Mach message) violates policies around
reply ports or its disposition.

This is usually a sign of port right mismanagement.

#### kGUARD_EXC_SEND_INVALID_RIGHT 0x00020000

- **ReportCrash Name**: `SEND_INVALID_RIGHT`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**:
   - `(0x01 << 56) | disposition`: copyin port descriptor failed,
   - `(0x02 << 56) | disposition`: copyin ool port descriptor failed,
   - `(0x03 << 56) | disposition`: copyin guarded port descriptor failed,

This exception is thrown when a caller is trying to send a message where one of
the port descriptors denotes a right that doesn't match the requested
disposition (for example, a make-send disposition for a port where the process
doesn't own a receive right).

This is usually a sign of port right mismanagement.

#### kGUARD_EXC_SEND_INVALID_VOUCHER 0x00040000

- **ReportCrash Name**: `SEND_INVALID_VOUCHER`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: disposition of the voucher port.

This exception is thrown when a caller is trying to send a message whose voucher
port (the `msgh_voucher_port` field of a Mach message) violates policies around
voucher ports or its disposition.

This is usually a sign of port right mismanagement.

#### kGUARD_EXC_RCV_INVALID_NAME 0x00080000

- **ReportCrash Name**: `RCV_INVALID_NAME`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: always zero.

This exception is thrown when a caller is trying to receive a message on a mach
port name for which it doesn't hold a port-set or receive right.

This is usually a sign of port right mismanagement.

### List of soft Mach Port Guard Exceptions

Some of the exceptions are never fatal (hitting them will only emit a simulated
crash log, and the process will keep going).

#### kGUARD_EXC_RCV_GUARDED_DESC 0x00100000

- **ReportCrash Name**: `RCV_GUARDED_DESC`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: always zero.

This exception is thrown when a caller is trying to receive a message containing
guarded port descriptors and it hasn't indicated that it knows how to parse them
(by passing the `MACH_RCV_GUARDED_DESC` flag to `mach_msg()`).

The usage of guarded port descriptor is a protocol agreement between the client
and the server, and a disagreement here is a programming mistake.

This guard is only enabled on development kernels at this time.

#### kGUARD_EXC_SERVICE_PORT_VIOLATION_NON_FATAL 0x00100001

- **ReportCrash Name**: N/A,
- **Target meaning**: the type of service port defense violation,
- **Payload meaning**: violator port name if we have it, zero otherwise.

This is the non fatal version of `kGUARD_EXC_SERVICE_PORT_VIOLATION_FATAL`, which is
used when the `service_port_defense_enabled` bootarg is not set.

#### kGUARD_EXC_PROVISIONAL_REPLY_PORT 0x00100002

- **ReportCrash Name**: N/A,
- **Target meaning**: always zero,
- **Payload meaning**: always zero.

This exception is thrown when a 1p process is trying to create a provisional
reply port on iOS. It is currently a soft crash to collect telemetry before
the actual enforcement.

#### kGUARD_EXC_OOL_PORT_ARRAY_CREATION 0x00100003

- **ReportCrash Name**: N/A,
- **Target meaning**: always zero.
- **Payload meaning**: always zero.

This is telemetry for processes creating a port with flag
MPO_CONNECTION_PORT_WITH_PORT_ARRAY without an entitlement

#### kGUARD_EXC_MOVE_PROVISIONAL_REPLY_PORT 0x00100004

- **ReportCrash Name**: N/A,
- **Target meaning**: the mach port name of the provisional reply port,
- **Payload meaning**: always zero.

This exception is thrown when a process opted for enhanced security v2 moves
the receive right of a provisional reply port out of its ipc space.

#### kGUARD_EXC_REPLY_PORT_SINGLE_SO_RIGHT 0x00100005

- **ReportCrash Name**: N/A,
- **Target meaning**: the mach port name of the reply port,
- **Payload meaning**: the copyin reason.

This exception is thrown when a process attempts to create more than
one single send-once right for a reply port. Reply ports are not allowed
to extend more than one single send-once right at any given moment.

#### kGUARD_EXC_MOD_REFS_NON_FATAL 0x00200000

- **ReportCrash Name**: `OVERDEALLOC_SOFT`,
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: same as `kGUARD_EXC_MOD_REFS`.

This is the same as `kGUARD_EXC_MOD_REFS`, except that this is delivered as a
soft error.

#### kGUARD_EXC_IMMOVABLE_NON_FATAL 0x00400000

- **ReportCrash Name**: `ILLEGALMOVE_SOFT`.
- **Target meaning**: the mach port name the incorrect operation targets,
- **Payload meaning**: same as `kGUARD_EXC_IMMOVABLE`.

This is the same as `kGUARD_EXC_IMMOVABLE`, except that this is delivered as a
soft error.

# XNU kernel: IPC space policy

Mach IPC Security concepts
==========================

This documentation aims at documenting various security concepts in this
subsystem. Each section covers a single concept, and will cover topics such as
motivation, design of the feature, and implementation details that are
important.

#### Motivation and design

Over time our IPC policies have grown in complexity and depend on several
parameters, to name a few: being a simulated process, a platform binary, or
having browser entitlements.

As a result, a notion of IPC space policy exists that projects all various
system policies into a single enum per IPC space. This policy is an inherent
immutable property of an IPC space which allows to query its value without
holding any locks.

#### Implementation details

The source of truth for IPC policies is the `struct ipc_space::is_policy` field,
which can be accessed with the `ipc_space_policy()` accessor.

This field is computed when a task IPC space is enabled (in
`ipc_task_enable()`), and is immutable for the lifetime of this space. In
addition to that, the field is dPACed in order to be resilient to early memory
corruption primitives.

For conveniency reasons, the policy bits of a space are injected in other enums
(such as `mach_msg_options64_t`).  The `IPC_SPACE_POLICY_BASE()` macro helps
forming types that extend the space policy.

### Pinned Entries

#### Motivation and design

Certain kinds of send rights have a well understood lifecycle on the system,
during which there must always be an extent send right alive for the port.
Obvious examples of this are task or thread control ports which must have
a live send right in their corresponding IPC space while the task or thread
they reference is alive.

In order to catch port management issues that could lead to various confused
deputies issues, the Mach IPC subsystem provides a notion of pinned send rights.
Pinned send rights is a concept of the Mach IPC Entry, which denotes that this
entry must always have at least one extent send right alive.

Pinning can be undone in two ways:

- when a port receive right is destroyed, pinning is no longer effective,
  and entries will be automatically unpinned as part of the dead-name check;
- unpinning can be explicitly requested by the kernel.

#### When and how to used pinned rights?

Pinned rights were designed to protect `mach_task_self()` and
`_pthread_mach_thread_self_direct()` which can lead to grave security bugs when
port lifecycle management mistakes are made. The bracketing there is very
simple:

- task ports are never unpinned;
- thread ports are unpinned when the thread terminates.

There might be other ports on the system which can use this facility, however
they must have the right shape: either the port dying (the receive right being
destroyed) is an adequate way to unpin the entry, or there must be a clearly
identified kernel path that can unpin the entry without any confusion with other
ports.

Adding unpinning paths that can't verify that the port being unpinned is
"theirs" would lead to weakening this feature and would reintroduce avenues
to confuse the system due to port mismanagement bugs.

#### Implementation details

Pinning is denoted by the `IE_BITS_PINNED_SEND` bit
of the `struct ipc_entry::ie_bits` field.

IPC entries gain this bit the first time the kernel calls
`ipc_port_copyout_send_pinned()` for a given port and IPC space.

When the `IE_BITS_PINNED_SEND` is set, then the `MACH_PORT_TYPE_SEND` bit must
be set too, with the `IE_BITS_UREFS()` for this entry being at least 1.

In order to respect that pinning is ignored immediately when a port becomes
dead, enforcing `IE_BITS_PINNED_SEND` semantics must be done under the space
lock, either right after a dead-name conversion check happened
(`ipc_right_check()` has been called) or by checking explicitly that the port
is still active (`ip_active()` returns true) when a dead-name conversion isn't
desirable.

#### Usage and enforcement

Task and thread control ports are pinned for all processes within the
owning IPC space of the task in question, for all processes on the system.

The `ipc_control_port_options` boot-arg determines the reaction of the system to
violations of pinning:

- hardened processes and above have hard enforcement of pinning rules (violating
  the rules terminates the process);
- other processes have a soft enforcement: violating pinning rules returns a
  `KERN_INVALID_CAPABILITY` error and generates a non fatal guard exception.

# XNU kernel: Layouts

IPC kmsg
========

IPC kmsg is the kernel representation of an in flight Mach IPC
message.

IPC kmsg have a complex in memory layout that is designed to separate kernel
pointers from user controled data. There are 4 layouts that we'll present in
this section.

#### Mach messages

IPC kmsg is meant to wrap a Mach message, which is made of 4 different parts,
some of them optional:
- a header (`mach_msg_header_t`) is always present;
- if `msgh_bits` has the `MACH_MSGH_BITS_COMPLEX` bit set, then a descriptor
  count and array of descriptors follows;
- then a body of bytes follows to pad the message up to `msgdh_size` bytes,
  (and can potentially be empty);
- lastly, a free floating "aux" data bag can carry ancilary data next to the
  message (it is used by libdispatch to carry over things like activity IDs
  for logging).

```
           ╭ ┌─[ mach_msg_header_t ]───────────────────────────────────┐ ╮
           │ │ msgh_bits                   (if MACH_MSGH_BITS_COMPLEX) │ │
           │ │ msgh_size                                ╷              │ │
           │ │ msgh_remote_port                         │              │ │
           │ │ msgh_local_port                          │              │ │
           │ │ msgh_voucher_port                        │              │ │
           │ │ msgh_id                                  ▼              │ │
           │ ├────────────────────────────┬────────────────────────────┤ │ contains
           │ │ body (pure data)           │ msgh_descriptor_count (dc) │ │ pointers
           │ ╎                            ├────────────────────────────┤ │ in kernel
           │ ╎                            │ descriptor #1              │ │
 msgh_size │ ╎                            │                            │ │
   bytes   │ ╎                            ├────────────────────────────┤ │
           │ ╎                            ╎                            ╎ │
           │ ╎                            ╎                            ╎ │
           │ ╎                            ├────────────────────────────┤ │
           │ ╎                            │ descriptor #dc             │ │
           │ ╎                            │                            │ │
           │ ╎                            ├────────────────────────────┤ ╯
           │ ╎                            │ body (pure data)           │
           │ ╎                            ╎                            ╎
           │ ╎                            ╎                            ╎
           │ │                            │                            │
           ╰ ├────────────────────────────┴────────────────────────────┤
             │ trailer (various sizes)                                 │
             │                                                         │
             │                                                         │
             │                                                         │
             │                                                         │
             │                                                         │
             └─────────────────────────────────────────────────────────┘

           ╭ ┌─[ mach_msg_aux_header_t ]───────────────────────────────┐
           │ │ msgdh_size                                              │
           │ │ msgdh_reserved                                          │
           │ ├─────────────────────────────────────────────────────────┤
msgdh_size │ │ payload (pure data)                                     │
           │ ╎                                                         ╎
           │ ╎                                                         ╎
           │ │                                                         │
           ╰ └─────────────────────────────────────────────────────────┘
```

Note that subsystems like MIG used to assume that the entire Mach message
from header to trailer was in contiguous memory, but that is no longer true,
and a Mach message in the kernel can be split in 3 separate non contiguous
parts:
- its header + descriptors (which contain kernel pointers in kernel);
- its pure data body and trailer;
- its auxiliary data payload.

#### The core IPC kmsg type: struct ipc_kmsg

As far as layout is concerned, an IPC kernel message is made of two halves: some
fields are always used and make up the "header" of the kmsg, and then some data
follows that is used in various ways depending on the `ikm_type` field of the
message.

```
             ┌─────────────────────────────────────────────────────────┐ ╮
             │                                                         │ │
             │                  ... header fields ...                  │ │
             │                                                         │ │
             ├─────────────────────────────────────────────────────────┤ │
             │ ikm_aux_size                                            │ │
             ├─────────────────────────────────────────────────────────┤ │ "header"
             │                                                         │ │
             │               ... more header fields ...                │ │
             │                                                         │ │
             ├─────────────────────────────────────────────────────────┤ │
             │ ikm_type                                                │ │
             ├────────────────────────────┬────────────────────────────┤ ┤
             │ ikm_big_data               │ ikm_small_data             │ │
             │                            │                            │ │
             │                            │                            │ │
             │                            │                            │ │
             │                            │                            │ │
             │                            │                            │ │
             │                            │                            │ │  "body"
             │                            │                            │ │
             │                            │                            │ │
             │                            ├────────────────────────────┤ │
             │                            │ ikm_kdata                  │ │
             │                            │ ikm_udata                  │ │
             │                            │ ikm_kdata_size             │ │
             │                            │ ikm_udata_size             │ │
             └────────────────────────────┴────────────────────────────┘ ╯
```

This data structure has 4 configurations, depending on the value of `ikm_type`,
detailed below.

#### IKM_TYPE_ALL_INLINED: no external allocation

For this kmsg type, there is no external allocation, and the `ikm_big_data`
inline buffer of the kmsg is used to fit all parts of the mach message this way:

```
             ┌─────────────────────────────────────────────────────────┐
             │                                                         │
             │                  ... header fields ...                  │
             │                                                         │
             ├─────────────────────────────────────────────────────────┤
        ╭────┼ ikm_aux_size                                            │
        │    ├─────────────────────────────────────────────────────────┤
        │    │                                                         │
        │    │               ... more header fields ...                │
        │    │                                                         │
        │    ├─────────────────────────────────────────────────────────┤
        │    │ ikm_type                         (IKM_TYPE_ALL_INLINED) │
        │    ├─┬─────────────────────────────────────────────────────┬─┤
        │    │ │                                                     │ │
        │    │ │                                                     │ │
        │    │ │          Mach message header + descriptors          │ │
        │    │ │                                                     │ │
        │    │ │                                                     │ │
        │    │ ├─────────────────────────────────────────────────────┤ │
        │    │ │                                                     │ │
        │    │ │                                                     │ │
        │    │ │                                                     │ │
        │    │ │             Mach message body + trailer             │ │
        │    │ │                                                     │ │
        │    │ │                                                     │ │
        │    │ │                                                     │ │
        │    │ └─────────────────────────────────────────────────────┘ │
        │    │                                                         │
        │    │                     (unused space)                      │
        │    │                                                         │
        │  ╭ │ ┌─────────────────────────────────────────────────────┐ │
        │  │ │ │                                                     │ │
        ╰─▶│ │ │           Mach message auxiliary payload            │ │
           │ │ │                                                     │ │
           ╰ └─┴─────────────────────────────────────────────────────┴─┘
```

#### IKM_TYPE_UDATA_OOL: external allocation for pure data

In this layout, the "pure" data of the Mach message (its body, trailer, and
auxiliary payload) is allocated out of line. The kmsg uses its `ikm_small_data`
inline buffer to store the Mach message header and descriptors, this way:

```
             ┌─────────────────────────────────────────────────────────┐
             │                                                         │
             │                  ... header fields ...                  │
             │                                                         │
             ├─────────────────────────────────────────────────────────┤
             │ ikm_aux_size                                            ┼────╮
             ├─────────────────────────────────────────────────────────┤    │
             │                                                         │    │
             │               ... more header fields ...                │    │
             │                                                         │    │
             ├─────────────────────────────────────────────────────────┤    │
             │ ikm_type                           (IKM_TYPE_UDATA_OOL) │    │
           ╭ ├─┬─────────────────────────────────────────────────────┬─┤◀─╮ │
           │ │ │                                                     │ │  │ │
           │ │ │                                                     │ │  │ │
        ╭─▶│ │ │          Mach message header + descriptors          │ │  │ │
        │  │ │ │                                                     │ │  │ │
        │  │ │ │                                                     │ │  │ │
        │  ╰ │ └─────────────────────────────────────────────────────┘ │  │ │
        │    │                                                         │  │ │
        │    │                     (unused space)                      │  │ │
        │    │                                                         │  │ │
        │    ├─────────────────────────────────────────────────────────┤  │ │
        │    │ ikm_kdata                                              ─┼──╯ │
        │    │ ikm_udata                                              ─┼──╮ │
        ╰────┼ ikm_kdata_size                                          │  │ │
        ╭────┼ ikm_udata_size                                          │  │ │
        │    └─────────────────────────────────────────────────────────┘  │ │
        │                                                                 │ │
        │                                 ╭───────────────────────────────╯ │
        │                                 │                                 │
        │  ╭ ┌────────────────────────────▼────────────────────────────┐    │
        │  │ │                                                         │    │
        │  │ │                                                         │    │
        │  │ │                                                         │    │
        │  │ │               Mach message body + trailer               │    │
        │  │ │                                                         │    │
        │  │ │                                                         │    │
        ╰─▶│ │                                                         │    │
           │ ├─────────────────────────────────────────────────────────┤    │
           │ │                     (unused space)                      │    │
           │ ├─────────────────────────────────────────────────────────┤ ╮  │
           │ │                                                         │ │  │
           │ │             Mach message auxiliary payload              │ │◀─╯
           │ │                                                         │ │
           ╰ └─────────────────────────────────────────────────────────┘ ╯
```

Note that there can be unused space in the pure data body due to the fact that
the size of user and kernel descriptors aren't the same and the kernel has to
anticipate for the "worse" size change possible.

#### IKM_TYPE_KDATA_OOL: legacy linear layout

In this layout, the entire Mach message is allocated out of line in a single
linear allocation. This is a legacy representation that is now only used for
DriverKit replies, with a fixed size of 0x17c0 bytes. Note that because of this,
there is never auxiliary data in this form.

This layout should no longer be used otherwise, as it mixes kernel pointers and
user controlled data in the same allocation.

```
             ┌─────────────────────────────────────────────────────────┐
             │                                                         │
             │                  ... header fields ...                  │
             │                                                         │
             ├─────────────────────────────────────────────────────────┤
             │ ikm_aux_size                                        (0) │
             ├─────────────────────────────────────────────────────────┤
             │                                                         │
             │               ... more header fields ...                │
             │                                                         │
             ├─────────────────────────────────────────────────────────┤
             │ ikm_type                           (IKM_TYPE_KDATA_OOL) │
             ├─────────────────────────────────────────────────────────┤
             │                                                         │
             │                                                         │
             │                                                         │
             │                                                         │
             │                     (unused space)                      │
             │                                                         │
             │                                                         │
             │                                                         │
             │                                                         │
             ├─────────────────────────────────────────────────────────┤
             │ ikm_kdata                                              ─┼──╮
             │ ikm_udata                                        (NULL) │  │
        ╭────┼ ikm_kdata_size                                          │  │
        │    │ ikm_udata_size                                      (0) │  │
        │    └─────────────────────────────────────────────────────────┘  │
        │                                                                 │
        │                                 ╭───────────────────────────────╯
        │                                 │
        │  ╭ ┌────────────────────────────▼────────────────────────────┐
        │  │ │                                                         │
        │  │ │                                                         │
        │  │ │            Mach message header + descriptors            │
        │  │ │                                                         │
        │  │ │                                                         │
        │  │ ├─────────────────────────────────────────────────────────┤
        │  │ │                                                         │
        │  │ │                                                         │
        │  │ │                                                         │
        ╰─▶│ │               Mach message body + trailer               │
           │ │                                                         │
           │ │                                                         │
           │ │                                                         │
           │ ├─────────────────────────────────────────────────────────┤
           │ │                     (unused space)                      │
           ╰ └─────────────────────────────────────────────────────────┘
```

#### IKM_TYPE_ALL_OOL: external allocations for both kernel data and pure data

In this layout, the "pure" data of the Mach message (its body, trailer, and
auxiliary payload) is allocated out of line like for the `IKM_TYPE_UDATA_OOL`
layout, however unlike this layout, the Mach message header and descriptors are
also allocated out of line, this way:

```
             ┌─────────────────────────────────────────────────────────┐
             │                                                         │
             │                  ... header fields ...                  │
             │                                                         │
             ├─────────────────────────────────────────────────────────┤
             │ ikm_aux_size                                            ┼─────╮
             ├─────────────────────────────────────────────────────────┤     │
             │                                                         │     │
             │               ... more header fields ...                │     │
             │                                                         │     │
             ├─────────────────────────────────────────────────────────┤     │
             │ ikm_type                             (IKM_TYPE_ALL_OOL) │     │
             ├─────────────────────────────────────────────────────────┤     │
             │                                                         │     │
             │                                                         │     │
             │                                                         │     │
             │                                                         │     │
             │                     (unused space)                      │     │
             │                                                         │     │
             │                                                         │     │
             │                                                         │     │
             │                                                         │     │
             ├─────────────────────────────────────────────────────────┤     │
             │ ikm_kdata                                              ─┼─╮   │
             │ ikm_udata                                              ─┼─┼─╮ │
        ╭────┼ ikm_kdata_size                                          │ │ │ │
      ╭─┼────┼ ikm_udata_size                                          │ │ │ │
      │ │    └─────────────────────────────────────────────────────────┘ │ │ │
      │ │                                                                │ │ │
      │ │                                 ╭──────────────────────────────╯ │ │
      │ │                                 │                                │ │
      │ │  ╭ ┌────────────────────────────▼────────────────────────────┐   │ │
      │ │  │ │                                                         │   │ │
      │ │  │ │                                                         │   │ │
      │ ╰─▶│ │            Mach message header + descriptors            │   │ │
      │    │ │                                                         │   │ │
      │    │ │                                                         │   │ │
      │    ╰ └─────────────────────────────────────────────────────────┘   │ │
      │                                                                    │ │
      │                                   ╭────────────────────────────────╯ │
      │                                   │                                  │
      │    ╭ ┌────────────────────────────▼────────────────────────────┐     │
      │    │ │                                                         │     │
      │    │ │                                                         │     │
      │    │ │                                                         │     │
      │    │ │               Mach message body + trailer               │     │
      │    │ │                                                         │     │
      │    │ │                                                         │     │
      ╰───▶│ │                                                         │     │
           │ ├─────────────────────────────────────────────────────────┤     │
           │ │                     (unused space)                      │     │
           │ ├─────────────────────────────────────────────────────────┤ ╮   │
           │ │                                                         │ │   │
           │ │             Mach message auxiliary payload              │ │◀──╯
           │ │                                                         │ │
           ╰ └─────────────────────────────────────────────────────────┘ ╯
```

Note that there can be unused space in the pure data body due to the fact that
the size of user and kernel descriptors aren't the same and the kernel has to
anticipate for the "worse" size change possible.

### Signing

IPC Kmsg have been the bread and butter of kernel exploitation for a decade,
due to how reachable it is, and how flexible its state machine is.

In order to reduce how appetizing this is, IPC kmsg inside of the kernel
use PAC in order to check the integrity of kernel messages.

#### Descriptor signing (Core XNU)

Inline descriptors are very interesting because an attacker can control their
count, content, and disposition at will, which lets them reach a fairly large
amount of primitives.

While messages are in flight in the kernel, the descriptors contain pointers
to various kernel objects. This has been a target of choice for attackers to
improve their early primitives.

In order to make descriptor pointers unattractive, XNU now signs these
descriptors inside the kernel anywhere it uses descriptors, by expanding
the types to form a union between:
- a user type prefixed with `u_`,
- an unsigned pointer variant prefixed with `kext_`,
- a signed pointer (keeping its current name).

For example, here is how a port descriptor type looks like in kernel:

```c
typedef struct {
        union {
                mach_port_t           __ipc_desc_sign("port") name;
                mach_port_t           kext_name;
                mach_port_t           u_name;
        };
        unsigned int                  pad2 : 16;
        mach_msg_type_name_t          disposition : 8;
        mach_msg_descriptor_type_t    type : 8;
        uint32_t                      pad_end;
} mach_msg_port_descriptor_t;
```

resulting in this type layout:

```
0x0000,[  0x10] (struct mach_msg_port_descriptor_t)) {
    0x0000,[   0x8] (anonymous union)) {
        0x0000,[   0x8] (__ptrauth(2,1,427) mach_port_t) name
        0x0000,[   0x8] (mach_port_t) kext_name
        0x0000,[   0x8] (mach_port_t) u_name
    }
    0x0008,[   0x4] (unsigned int : 0x10) pad2
    0x000a,[   0x4] (mach_msg_type_name_t : 0x08) disposition
    0x000b,[   0x4] (mach_msg_descriptor_type_t : 0x08) type
    0x000c,[   0x4] (uint32_t) pad_end
}
```

#### Descriptor signing (kernel extensions)

On macOS where kernel extensions exist and use the arm64e slice,
the ABI is already set and signing kernel pointers would be an ABI break.

Fortunately, IPC kmsgs are not ABI, and the way kernel extensions
interact with Mach is via three calls:
- `mach_msg_send_from_kernel` to perform "one way" messaging,
- `mach_msg_rpc_from_kernel` to perform query/reply messaging,
- `mach_msg_destroy_from_kernel` to dispose of the rights in a message buffer.

In order to hide the PAC ABI that XNU uses, these 3 entry points are specialized
for kernel extensions (using symbol names ending in `_proper` for historical
reasons). These entry points propagate that the caller is a kernel extension
to the `ipc_kmsg_get_from_kernel()` or `ipc_kmsg_put_to_kernel()` functions
who are responsible for moving message data between the kernel extension
provided buffers and the `ipc_kmsg_t` structures.

These kext buffers tend to be short lived, which means that the vast majority
of in flight messages have signed descriptors at rest.

#### Header/trailer signing

Unlike descriptors which actually do not really tend to be manipulated by code
a lot but more used as a serialization format, `mach_msg_header_t` is used
pervasively, (mem)copied around, and a very well established ABI. Signing
its port pointers would be extremely desirable, but also an ABI nightmare.

Instead, the header (and trailer) are signed with gPAC as soon as headers
are formed/copied-in. This signature covers the message descriptor count,
and is diversified with the kmsg address.

When a message is about to be used to return information to userspace in any
shape or form, the signature is being validated and the descriptor count
of the message returned as a side effect of checking the signature. This
descriptor count is then used as the source of truth for indexing in
descriptors, which should dramatically reduce tampering risks.

# XNU kernel: Port Types

Mach IPC Port Types
==========================

This document is not a tutorial on or encouragement to write new mach code, but
serves as documentation for darwin engineers to map security policies to ports
used in the lower layers of the OS. See the warning/disclaimer at
https://at.apple.com/dont_write_new_mach_code and come talk to us in
#help-darwin before using the knowledge contained here.

A port can have exactly one of the following types, and we describe what each
port means from the userspace perspective, including what you are/aren't allowed
to do with a particular port and how to construct it. The source of truth for
security policies in the kernel is the `ipc_policy_array` in `ipc_policy.c`

#### IOT_PORT_SET
##### Creation
- `mach_port_allocate(... MACH_PORT_RIGHT_PORT_SET ...)`
##### Behavior/Usage
- Allows you to monitor an entire set of ports for messages at once, similar to
`select(2)`
##### Security Restrictions
- No special security restrictions on this port

#### IOT_PORT
##### Creation
- Your standard port that you obtain through the port allocation APIs if you
don't pass any special flags.
##### Behavior/Usage
- Sends traditional mach messages and is generally associated with "raw mach" -
new code generally should not use these.
##### Security Restrictions
- No special security restrictions on this port

#### IOT_SERVICE_PORT
##### Creation
- pass `MPO_SERVICE_PORT` to `mach_port_construct`
##### Behavior/Usage
- Used by `launchd` as the port which drives the launch-on-demand behavior of
services/daemons on the system. Clients lookup the service port for some service
using `bootstrap_lookup` and then can form a connection with that service.  -
`launchd` reclaims these ports when the process owning the service port is
killed so that the service port is always active.
##### Security Restrictions
- This is the "hardened" version of the service port which has various security
policies such as immovabile receive right and enforced reply port semantics.  -
`launchd` enforces that all platform binary services use this version of the
service port (as opposed to the `WEAK` version below), and allows third parties
to opt into this following the completion of rdar://137633308. See the `launchd`
documentation for more details about how to opt into this restriction - The
kernel will enforce that platform restrictions binaries receive this version of the service
port following completion of rdar://133304899.

#### IOT_WEAK_SERVICE_PORT
##### Creation
- pass `MPO_WEAK_SERVICE_PORT` to `mach_port_construct`
##### Behavior/Usage
- Same feature set and usage as `IOT_SERVICE_PORT` above, the only difference is
the associated security policy.
##### Security Restrictions
- No security hardening. Launchd entirely controls which processes get the weak
vs. "strong" service ports, and the kernel will eventually enforce that launchd
has created the right kind of port for hardened processes. See `launchd`
documentation for more info.

#### IOT_CONNECTION_PORT
##### Creation
- pass `MPO_CONNECTION_PORT` to `mach_port_construct`
##### Behavior/Usage
- A connection port models an established connection between two parties,
commonly between a client and a service, but it's also generalizable to peer
connections.
##### Security Restrictions
- We assume that the handshake mechanism to create the connection between these
two parties is sufficiently hardened, so the security boundary we want to
protect here is that the connection and its replies are contained between the
two parties. To accomplish this the connection port is marked as immovable
receive and requires reply port semantics, both of which combined kills man in
the middle attacks at this layer.

#### IOT_CONNECTION_PORT_WITH_PORT_ARRAY
##### Creation
- pass `MPO_CONNECTION_PORT_WITH_PORT_ARRAY` to `mach_port_construct`
##### Behavior/Usage
- Serves as a connection port, however does not have the mechanics/behaviors
of `IOT_CONNECTION_PORT`. Unlike other port types, this type is allowed to
receive out-of-line port array descriptors (`MACH_MSG_OOL_PORTS_DESCRIPTOR`)
in platform binaries. For enhanced security v2, it's the only port type that
is allowed to receive `MACH_MSG_OOL_PORTS_DESCRIPTOR`.
- In addition to that, we enforce the following restrictions on messages with
`MACH_MSG_OOL_PORTS_DESCRIPTOR` descriptor (also, only for platform binaries):
  1. a message cannot carry more than ONE single OOL port array.
  2. the only allowed disposition is `MACH_MSG_TYPE_COPY_SEND`.

##### Security Restrictions
- Can only be created by binaries that have the
`com.apple.developer.allow-connection-port-with-port-array` entitlement.

#### IOT_EXCEPTION_PORT
##### Creation
- pass `MPO_EXCEPTION_PORT` to `mach_port_construct`
##### Behavior/Usage
- Used in mach exception handling, if you have the entitlement
`com.apple.security.only-one-exception-port` then you must use the
`task_register_hardened_exception_handler` workflow which only accepts this type
of port. Otherwise the historical, non-hardened exception handling workflow
using `task_set_exception_ports` accepts either a standard `IOT_PORT` or an
`IOT_EXCEPTION_PORT`.
##### Security Restrictions
- This port must be immovable receive when using the hardened exception flow to
ensure that exceptions cannot be diverted and handled/stalled outside of the
process generating them.

### Reply Ports
- If your port type requires reply port semantics, then you must use one of the
following reply port types as the reply field (`msgh_local_port`) when sending a
message to `p`. See reply port
defense for more details.

#### IOT_REPLY_PORT
##### Creation
- pass `MPO_REPLY_PORT` to `mach_port_construct`
##### Behavior/Usage
- A reply port exists in your space, and you use it to receive replies from
clients in response to messages that you send them. It's intended to model
synchronous IPC where you send a message to a peer and expect a single message
in response.
##### Security Restrictions
- Reply ports guarantee that a reply comes back to you from the person you are
messaging - in other words, it counters person-in-the-middle attacks. It
accomplishes this by using send-once rights to ensure that *exactly* one reply
from the destination will come back to your reply port, which is marked as
immovable receive, and the send right must be a make-send-once so that it cannot
be moved after its creation.

#### IOT_SPECIAL_REPLY_PORT
##### Creation
- Created by the kernel: libxpc and dispatch call into
`thread_get_special_reply_port` to obtain the send/receive right for this
thread-specific port.
##### Behavior/Usage
- Has the same properties as a reply port above, but this is used by libxpc and
dispatch to provide turnstile/importance inheritance capabilities.
##### Security Restrictions
- same as reply ports above

#### IOT_PROVISIONAL_REPLY_PORT
##### Creation
- pass `MPO_PROVISIONAL_REPLY_PORT` to `mach_port_construct`
##### Behavior/Usage
- This has the mechanics of a normal `IOT_PORT` in that it has no special
behaviors/usage/restrictions, but it counts as reply port for the purposes of
enforced reply port semantics.
##### Security Restrictions
- None, this requires special entitlements in platform restrictions binaries.

## Violations of Port Security Policies

If you violate the security policies outlined above, expect to receive a
`mach_port_exc_guard` exception, which will either emit telemetry or fatally
crash your process depending on the enforcement level of the security violation.
See List of fatal Mach IPC guard
exceptions or
at.apple.com/exc-guard for more details.

# XNU kernel: Coalitions

A look at coalitions and how they're implemented in XNU.

### Overview

A coalition is a group of related processes.

Currently there are two types of coalition: *resource coalitions* and *jetsam coalitions*. Each process on the system is a member of one of each.

Coalition membership is preserved across `fork`, `exec` and `posix_spawn`, and cannot be changed after a process is created.

`launchd` is responsible for creating, destroying and reaping coalitions (via `coalition_create`, `coalition_terminate` and `coalition_reap`). It's also responsible for spawning process into specific coalitions via `posix_spawn`+`posix_spawnattr_setcoalition_np`. These interfaces are for `launchd`'s use only (or unit testing XNU itself). Fundamentally, a coalition is intended to represent a `launchd` job.

Each coalition has a 64-bit ID (both resource and jetsam coalitions share the same ID space). ID 1 includes the `kernel_task` and `launchd`.

Coalition IDs are not re-used (they are assigned monotonically by the kernel). However, since empty coalitions are valid, `launchd` tries to keep a single coalition per loaded service and spawn into an existing coalition rather than create a new one each time the service restarts. Apps usually get a fresh coalition on each launch.

Each process occupies a *role* in its coalition: one process is tagged as the `COALITION_TASKROLE_LEADER`, XPC services have `COALITION_TASKROLE_XPC`, and app extensions have `COALITION_TASKROLE_EXT`, etc.

`launchd` additionally stores a name string for each coalition; this can be obtained via XPC. This comes from the `Label` plist key / bundle ID / App name depending on the type of process. Jetsam coalitions, unlike resource coalitions, have a short/pretty name passed into `DEVELOPMENT` kernels. This is for quick debugging of thread groups and must not be used for any decisions on device.

### Resource Coalitions

Resource coalitions are used by things like Activity Monitor to aggregate CPU usage, energy consumption, I/O etc. The idea is we can make statements like 'Safari is using 50% CPU' even if Safari has 10 different processes using 5% CPU each.

Every few minutes, powerlog samples the resource usage of each coalition on the system. This data ultimately feeds into the Battery UI that's displayed to users.

We also use resource coalitions to drive the 'significant energy usage' report in macOS.

Unlike jetsam coalitions, App extensions (which usually have a different vendor to their host app) are spawned into their own resource coalition for separate tracking.

To query resources used by a given coalition, call `coalition_info_resource_usage`. From the command line you can use `coalitionctl show`.

#### Ledgers

A ledger is a lightweight key-value store that we use to track various metrics. Ledgers are created from a template, which determines the set of keys (which we call 'entries'). For example, each task has a ledger containing entries like `cpu_time` and `wired_mem`.

Entries are essentially 64-bit counters that increment monotonically (which is done via `ledger_credit*`). However some fields like `wired_mem` can logically decrease over time; this is implemented by incrementing a second 64-bit counter called 'debit' (via `ledger_debit*`) so that the overall `wired_mem` usage at a moment in time can be computed via `credit - debit` (sometimes called the 'balance').

Since ledgers are fundamentally lock-free, it's possible that readers may see bogus values. For example, if one thread writes entry A and then entry B, a reader thread might only see the update to A. Therefore computing metrics from multiple entries should be done with care.

Ledgers also help us implement resource limits like 'this process should use no more than 10 seconds of CPU time in a 20 second period'. This is implemented via timers that 'refill' ledger debit periodically (see `ledger_refill`). Each credit/debit operation checks if the new balance exceeds the desired limit and invokes appropriate callbacks (e.g to kill the task).

Each thread, task, and resource coalition has its own separate ledger. Thread ledgers currently *only* store `cpu_time`. Task ledgers have many other entries like memory usage, I/O, etc. Resource coalitions have a ledger that's instantiated from the task ledger template. Confusingly there's also a `resource_monitor_ledger` attached to each coalition which has a single `logical_writes` entry.

When `cpu_time` is updated (at context switch), both the task and thread ledger is incremented. Therefore the `cpu_time` in the task's ledger is always equal to the sum of its threads, plus that of any threads that have exited. On the other hand, the coalition's ledger is only updated when a task dies. At this point, all entries in the task's ledger are added into the coalition's ledger (see the `ledger_rollup` call in `i_coal_resource_remove_task`).

#### Gathering resource usage

Calculating the current resource usage of a coalition is a surprisingly tricky process, since data is stored in a number of places. The logic for this lives in `coalition_resource_usage_internal`.

Fundamentally the goal is to sum the resources used by all tasks in the coalition, plus that of any dead tasks.

We create a temporary ledger, into which we sum the coalition's ledger (which holds resources from dead tasks), then iterate alive tasks and sum their ledgers too.

Some data like energy usage is tracked by `recount` (see recount.md) rather than ledgers, so we sum this information in a similar manner.

This is all done while holding the `coalition_lock`, which ensures we don't double count if a task dies while we iterate. Nothing stops a task updating its own ledger while we iterate, and while this could result in bogus data, increments are generally small enough that this is benign.

#### CPU time and energy billing

Through the magic of Mach vouchers, XNU can track CPU time and energy consumed *on behalf of* other processes.

For example, suppose a task sends an XPC request to `launchd`, which does some computation and sends a response. We would like to track the computation between request and response as done by the task itself rather than `launchd`.

This information is surfaced in the following members of `struct coalition_resource_usage`:

* `{cpu_time,energy}_billed_to_others` stores the amount of `cpu_time`/`energy` that *we* performed *on behalf of* other coalitions.
* `{cpu_time,energy}_billed_to_me` stores the amount of `cpu_time`/`energy` that *other* coalitions performed for us.
* `cpu_time`/`energy` stores the 'raw' amount of time/energy that was consumed by our processes.

Therefore, the logical amount of `cpu_time`/`energy` that a coalition has consumed can be computed by `cpu_time + cpu_time_billed_to_me - cpu_time_billed_to_others` (and likewise for `energy`).

Note that these fields are summed per-task, so in the case where `x` amount of `cpu_time` is billed between two tasks in the same coalition, one task's `cpu_time_billed_to_me` will increment by `x`, and the other task's `cpu_time_billed_to_others` will *also* increment by `x`. Therefore the coalition's billing-related fields will increment despite no work being done outside of the coalition itself. In other words, both `*_billed_to_{me,others}` must be jointly considered for accurate accounting (as is done by the expression above).

We also surface `gpu_energy`/`gpu_energy_billed_to_{me,others}` but this is updated by the GPU kext rather than XNU. We expose the following KPIs for this purpose:

* `current_energy_id`: returns a unique 'energy ID' for the current task's resource coalition (exposed as an opaque ID)
* `task_id_token_to_energy_id`: produces an energy ID from a particular task port name
* `energy_id_report_energy`: looks up the resource coalition from energy ID, and increments `gpu_energy`/`gpu_energy_billed_to_{me,others}` as appropriate.

ANE billing information is not yet captured: rdar://122812962 (Capture ANE energy billed to me and others per coalition).

#### Bank objects

The above fields are tracked by 'bank' objects attached to vouchers, which are sent along with Mach IPC messages. A full treatment of vouchers is beyond the scope of this document, but using our previous 'task doing XPC to `launchd`' example, the mechanism can be summarized as follows:

When `launchd` receives the message, it 'adopts' the voucher which binds the bank to its thread (see `thread->ith_voucher`). When `launchd` is done, the voucher is un-bound. Note that voucher tracking is implemented in libxpc/libdispatch so anyone using those libraries gets this automatically.

Bank objects are split into two halves:

A *bank account* is essentially just a small ledger with entries for `cpu_time` and `energy`. When a thread adopts a voucher with a bank attribute, we point to this ledger in `thread->t_bankledger` (see `bank_swap_thread_bank_ledger`). Then, any updates to the task's `cpu_time` or `energy` are *also* added onto `thread->t_bankledger`.

A *bank task* is an object that provides linkage between a task and its associated *bank accounts*. For example, if we do an IPC to 3 other tasks, we'd like to link ourselves to those 3 separate bank accounts. The `bank_task->bt_accounts_to_{pay,charge}` lists track precisely this information.

Each task is essentially 1-1 with a `bank_task`. However, a `bank_task` may outlive its associated task in case the task dies but is still being billed by someone else.

When a *bank account* is deallocated (due to vouchers getting released, meaning tasks have completed their work), we rollup/sum the accumulated `cpu_time`/`energy` from the bank account as follows:

* The 'bank merchant' (returning to the previous example, this would be `launchd`) has its `*billed_to_others` task ledger entry incremented by the amount stored in the bank's ledger
* The 'bank holder' (this would be the other task) has its `*billed_to_me` task ledger entry incremented by the amount stored in the bank's ledger.

The logic for this lives in `bank_account_dealloc_with_sync`/`bank_rollup_chit_to_task`.

#### Bugs

As described above, on-behalf-of accounting is only added into to the task ledgers when bank accounts/vouchers are deallocated. If the voucher has been open for a long time, this may be a large amount of `cpu_time`/`energy` in one instant.

Since `coalition_info_resource_usage` does not try to iterate outstanding bank accounts, this means callers may observe very large increments in `{cpu_time,energy}_billed_to_{me,others}`, especially in the presence of voucher leaks.

On the other hand, the raw `cpu_time`/`energy` values increment pretty much continously. As a result, the logical consumption `cpu_time + cpu_time_billed_to_me - cpu_time_billed_to_others` may appear to go backwards when `*_others` is incremented by a large amount (and likewise for `energy`).

In other words, a process/coalition may appear to *bill out* more cpu_time/energy than it actually consumed in a given period: rdar://92275084 (In coalition_resource_usage, energy_billed_to_others > energy, resulting in a negative number for 'billed_energy'). That'd be like going on a business trip and expensing that fancy dinner you had with your friends two months ago...

Note that the inequality `cpu_time_billed_to_others <= cpu_time` still holds at any given instant (as reported by `coalition_info_resource_usage`), but this is *not* true when looking at deltas between two samples. And likewise, each field increments monotonically, but the overall quantity `cpu_time + cpu_time_billed_to_others - cpu_time_billed_to_others` does not.

Another 'bug' is that if a task dies, and is then subsequently billed for some work by another task, this information is dropped on the floor. This is NTBF but in an ideal world we would track this on the coalition.

### Jetsam Coalitions

Each process is also a member of a jetsam coalition.

This is designed to encapsulate 'an app and all its subprocesses'. For example, App extensions are spawned into separate *resource* coalitions from their host app, but inherit the host app's *jetsam* coalition. XPC services/App extensions can opt out of this via the `_AbandonCoalition` key in `Info.plist`.

The primary function of jetsam coalitions is to aggregate memory usage across entire applications (app level footprint). When jetsam needs to reclaim memory, it tries to kill processes associated with the most memory-intensive visible app.

The scheduler and CLPC also look at jetsam coalitions to determine which processes are P-core eligible. In particular, the thread group of a jetsam coalition led by a P-core capable process will be allowed to use P-cores. This could have been its own coalition type but the rules matched the existing jetsam coalition.

When in Game Mode, jetsam coalitions are used to throttle non-game apps.

# XNU kernel: CPU Counters

The xnu subsystems that manage CPU performance counters.

### Overview

CPU performance counters are hardware registers that count events of interest to efficient CPU execution.
Counters that measure events closely correlated with each CPU's execution pipeline are managed by the Core Performance Monitoring Unit (CPMU).
The CPMU contains both fixed instructions and cycles counters, as well as configurable counters that can be programmed to count any of several hundred possible events.
In addition to the CPMU, the Last Level Cache (LLC) hosts the Uncore Performance Monitoring Unit (UPMU), which measures effects that aren't necessarily correlated to a single CPU.
All counters in the UPMU are configurable.

Counters are typically used in one of two ways:

1. In "counting" mode, their counts are periodically queried and tallied up for a duration of interest.
2. In "sampling" mode, the counters are programmed to generate a Performance Monitor Interrupt (PMI) periodically, during which the currently running code can be sampled, like a time profiler.

### Subsystems

There are several subsystems that provide access to CPU counter hardware:

- kpc: The Kernel Performance Counter system is the oldest subsystem and still manages the configurable CPMU counters.
It can use PMIs from these counters to trigger kperf samples and counter values can be recorded in kperf samples.

- Monotonic: The Monotonic system provides access to the fixed CPMU counters with limited support for PMIs.
Additionally, the UPMU is entirely provided by a Monotonic dev node interface.

- cpc: The CPU Performance Counter subsystem provides a policy layer on top of kpc and Monotonic to prevent malicious use of the hardware.

Eventually, cpc will subsume kpc's and Monotonic's roles in the system.

### Integrations

- The Recount subsystem makes extensive use of the fixed CPMU counters to attribute CPU resources back to threads and processes.

- Microstackshot telemetry is sampled periodically using the CPMU's cycle PMI trigger.

- Stackshot includes cycles and instructions for each thread container in its kcdata.

- The kperf profiling system can trigger samples of thread states and call stacks using CPMU PMIs, allowing it to sample thread states and call stacks.
And CPU counter values can be sampled by kperf on other triggers, like timers or kdebug events.

### See Also

- <doc:recount>

# XNU kernel: Multithreaded Stackshot

Stackshot has been retrofitted to take advantage of multiple CPUs. This document
details the design of multithreaded stackshot.

### Terminology

- **Initiating / Calling CPU**: The CPU which stackshot was called from.
- **Main CPU**: The CPU which populates workqueues and collects global state.
- **Auxiliary CPU**: A CPU which is not the main CPU.
- **KCData**: The containerized data structure that stackshot outputs. See
  `osfmk/kern/kcdata.h` for more information.

### Overview

When a stackshot is taken, the initiating CPU (the CPU from which stackshot was
called) sets up state. Then, it enters the debugger trap, and IPIs the other
cores into the debugger trap as well. The other CPUs call into stackshot from
the debugger trap instead of spinning, and determine if they are eligible to
work based on perfcontrol's recommendation. (We need to do this because even if
a CPU is derecommended due to thermal limits or otherwise, it will still be
IPI'd into the debugger trap, and we want to avoid overheating the CPU).

On AMP systems, a suitable P-core is chosen to be the “main” CPU, and begins
populating queues of tasks to be put into the stackshot and collecting bits of
global state (On SMP systems, the initiating CPU is always assigned to be the
main CPU).

The other CPUs begin chipping away at the queues, and the main CPU joins
in once it is done populating them. Once all CPUs are finished, they exit the
debugger trap, interrupts are re-enabled, and the kcdata from all of the CPUs
are collated together by the caller CPU. The output is identical to
single-threaded stackshot.

It is important to note that since stackshot happens outside of the context of
the scheduler and with interrupts disabled, it does not use "actual" threads to
do its work - each CPU has its own execution context and no context switching
occurs. Nothing else runs on the system while a stackshot is happening; this
allows for stackshot to grab an atomic snapshot of the entire system's state.

### Work Queues

In order to split up work between CPUs, each task is put into a workqueue for
CPUs to pull from. On SMP systems, there is only one queue. On AMP systems,
there are two, and tasks are sorted between the queues based on their
"difficulty" (i.e. the number of threads they have). E cores will work on the
easier queue first, and P cores will work on the harder queue first. Once a CPU
finishes with its first queue, it will move on to the other.

If latency collection is enabled, each CPU will record information about its run
in a `stackshot_latency_cpu` structure in the KCData. This includes information
such as the amount of time spent waiting for the queue and the number of tasks /
threads processed by the CPU during its run.

### Buffers and Memory

Stackshot is given a fixed-size buffer upfront since it cannot allocate any
memory for itself. The size estimation logic in multithreaded stackshot is
improved from that of singlethreaded stackshot - it uses various heuristics such
as the number of tasks and threads on the system, the flags passed, sizes of
data structures, and a fudge factor to give a reasonable estimate for a buffer
size. Should the buffer be too small, stackshot will try again with a bigger
one. The number of tries is recorded in the `stackshot_latency_collection_v2`
struct if latency collection is enabled.

#### Bump Allocator

Stackshot uses a basic per-cluster bump allocator to allocate space within the
buffer. Each cluster gets its own bump allocator to mitigate cache contention,
with space split evenly between each cluster. If a cluster runs out of buffer
space, it can reach into other clusters for more.

Memory that is freed is put into a per-cluster freelist. Even if the data was
originally allocated from a different cluster's buffer, it will be put into the
current cluster's freelist (again, to reduce cache effects). The freelist is a
last resort, and is only used if the current cluster's buffer space fills.

Each CPU will report information about its buffers in its
`stackshot_latency_cpu` struct. This includes the total amount of buffer space
used and the amount of buffer space allocated from other clusters.

#### Linked-List kcdata

Each CPU needs its own kcdata descriptor, but we don't know exactly how big each
one should be ahead of time. Because of this, allocate kcdata buffers in
reasonably-sized chunks as we need them. We also want the output to have each
task in order (to keep the output identical to singlethreaded stackshot), so we
maintain a linked list of these kcdata chunks for each task in the queue.

The chunks are sized such that only one is needed for the average task. If we
have any extra room at the end of the current chunk once we finish with a task,
we can add it to the freelist - but this is not ideal. So, stackshot uses
various heuristics including flags and current task / thread counts to estimate
a good chunk size. The amount of memory added to the freelist is reported by
named uint64 in the KCData (`stackshot_buf_overhead`).

```
 Workqueue

⎡ Task #1 ⎤
⎢  CPU 0  ⎥
⎣ kcdata* ⎦-->[ KCData A ]--[ KCData B ]
⎡ Task #2 ⎤
⎢  CPU 1  ⎥
⎣ kcdata* ⎦-->[ KCData C ]
⎡ Task #3 ⎤
⎢  CPU 2  ⎥
⎣ kcdata* ⎦-->[ KCData D ]--[ KCData E ]--[ KCData F ]
    ...
```

One the stackshot is finished and interrupts are reenabled, this data is woven
back together into a single KCData buffer by the initiating thread, such that it
is indistinguishable from the output of a singlethreaded stackshot (essentially,
we memcpy the contents of each kcdata chunk into a single buffer, stripping off
the headers and footers).

### “Tracing”

In debug and development builds, Stackshot takes a "trace" of itself during
execution. There are circular per-cpu buffers containing a list of tracepoints,
which consist of a timestamp, line number, and an arbitrary uintpr_t-sized piece
of extra data. This allows for basic tracing of stackshot's execution on each
CPU which can be seen from a debugger.

By default, tracepoints are only emitted when stackshot runs into an error (with
the error number as the data), but it's trivial to add more with the
`STACKSHOT_TRACE(data)` macro.

An lldb macro is in the works which will allow this data to be examined more
easily, but for now, it can be examined in lldb with `showpcpu -V
stackshot_trace_buffer`.

### Panics

During a panic stackshot, stackshot handles basically identically to how it did
before (with a single CPU/thread) - with the only difference being that we can
now take a stackshot if the system panicked during a stackshot, since state has
been compartmentalized. If the system panics during a panic stackshot, another
stackshot will not be taken.

Since stackshot takes place entirely from within the debugger trap, if an
auxilliary CPU (i.e. a CPU other than the one which initiated the stackshot)
panics, it will not be able to acquire the debugger lock since it is already
being held by the initiating CPU. To mitigate this, when a CPU panics during a
stackshot, it sets a flag in stackshot's state to indicate there was a panic by
calling into `stackshot_cpu_signal_panic`.

There are checks for this flag at various points in stackshot, and once a CPU
notices it is set, it will spin in place. Before the initiating CPU spins in
place, it will release the debugger lock. Once all CPUs are spinning, the panic
will continue.

### Future Work

- It might be more elegant to give stackshot its own IPI flavor instead of
  piggybacking on the debugger trap.
- The tracing buffer isn't easily inspected - an LLDB macro to walk the circular
  buffer and print a trace would be helpful.
- Chunk size is currently static for the entire stackshot - instead of
  estimating it once, we could estimate it for every task to further eliminate
  overhead.

# XNU kernel: Recount

CPU resource accounting interfaces and implementation.

### Overview

Recount is a resource accounting subsystem in the kernel that tracks the CPU resources consumed by threads, tasks, coalitions, and processors.
It supports attributing counts to a specific level of the CPU topology (per-CPU and per-CPU kind).
ARM64 devices with a fast timebase read and Intel devices can track time spent in the kernel (system) separately from user space.
64-bit, non-virtualized (e.g. _not_ running under a hypervisor) devices also accumulate instructions and cycles at each context switch.
These two metrics are abbreviated to cycles-per-instruction, or CPI, for brevity.
ARM64 devices can also track task and thread energy in nanojoules,
but only at the granularity of thread context switch,
not between user and system.

By default, Recount tracks its counters per-CPU kind (e.g. performance or efficiency) for threads, per-CPU for tasks, and per-CPU kind for coalitions.

### High-Level Interfaces

These interfaces report counter data to user space and are backed by Recount.

| Interface                   | Entity      | Target        | Tests | Time | CPI | Energy | Perf Levels | Secure |
| --------------------------: | ----------- | ------------- | :---: | :--: | :-: | :----: | :---------: | :----: |
|                 `getrusage` | task        | self/children |  FP   |  ✓¹  |     |        |             |        |
|           `prod_pid_rusage` | task        | pid           |  FP   |  ✓   |  ✓  |   ✓    |     ✓²      |   ✓²   |
|          `PROC_PIDTASKINFO` | task        | pid           |  FP   |  ✓   |  ✓  |        |     ✓²      |        |
|           `TASK_BASIC_INFO` | task        | task port     |  FP   |  ✓¹  |     |        |             |        |
|    `TASK_ABSOLUTETIME_INFO` | task        | task port     |  FP   |  ✓   |     |        |             |        |
|           `TASK_POWER_INFO` | task        | task port     |  FP   |  ✓   |     |        |             |        |
| `TASK_INSPECT_BASIC_COUNTS` | task        | task inspect  |   P   |      |  ✓  |        |             |        |
|         `THREAD_BASIC_INFO` | thread      | thread port   |   P   |  ✓   |     |        |             |        |
|      `THREAD_EXTENDED_INFO` | thread      | thread port   |       |  ✓   |     |        |             |        |
|           `proc_threadinfo` | thread      | thread ID     |       |  ✓   |     |        |             |        |
|         `proc_threadcounts` | thread      | thread ID     |   F   |  ✓   |  ✓  |   ✓    |      ✓      |        |
|         `thread_selfcounts` | thread      | self          |  FP   |  ✓   |  ✓  |   ✓    |      ✓      |        |
|          `thread_selfusage` | thread      | self          |  FP   |  ✓   |     |        |             |        |
|            `coalition_info` | coalition   | coalition ID  |   F   |  ✓   |  ✓  |   ✓    |     ✓²      |        |
|        `HOST_CPU_LOAD_INFO` | system      | all           |       |  ✓   |     |        |             |        |
|   `PROCESSOR_CPU_LOAD_INFO` | processor   | port          |       |  ✓   |     |        |             |        |
|                 `stackshot` | task/thread | all           |   P   |  ✓   |  ✓  |        |     ✓²      |        |
|                      DTrace | thread      | any           |       |  ✓   |  ✓  |        |             |        |
|                       kperf | task/thread | any           |       |  ✓   |  ✓  |        |     ✓²      |        |

- Under Tests, "F" is functional and "P" is performance.
- ¹ Time precision is microseconds.
- ² These return overall totals and hard-code a separate, P-core-only value.

### LLDB

The `recount` macro inspects counters in an LLDB session and is generally useful for retrospective analysis of CPU usage.
Its subcommands print each metric as a column and then uses rows for the groupings, like per-CPU or per-CPU kind values.
Tables also include formulaic columns that can be derived from two metrics, like CPI or power.
By default, it prints the times in seconds, but the `-M` flag switches the output to Mach time values.

- `recount thread <thread-ptr> [...]` prints a table of per-CPU kind counts for threads.

- `recount task <task-ptr> [...]` prints a table of per-CPU counts for tasks.
	- `-T` prints the task's active thread counters in additional tables.
	- `-F <name>` finds the task matching the provided name instead of using a task pointer.

- `recount coalition <coalition-ptr>` prints a table of per-CPU kind counts for each coalition, not including the currently-active tasks.
Coalition pointers can be found with the `showtaskcoalitions` macro, and should be _resource_ coalitions.

- `recount processor <processor-ptr-or-cpu-id>` prints a table of counts for a processor.
	- `-T` prints the processor's active thread counters in an additional table.
	- `-A` includes all processors in the output.

- `recount diagnose` prints information useful for debugging the Recount subsystem itself.

- `recount triage` is meant to be used by the automated panic debug scripts.

### Internals

Accounting for groups of entities like threads and tasks starts with a `recount_plan_t`, declared using `RECOUNT_PLAN_DECLARE` and defined with `RECOUNT_PLAN_DEFINE`, which takes the topology, or granularity, of the counting.
The plan topology defines how many `recount_usage` structures are needed.
To count CPU resource usage, a `struct recount_usage` has the following fields:

- `ru_metrics[RCT_LVL_COUNT]`: metrics accumulated in each exception level
- `ru_energy_nj`: the energy consumed by a CPU, in nano-Joules with `CONFIG_PERVASIVE_ENERGY`

The metrics are stored in a `recount_metrics` structure with the following fields:

- `ru_time_mach`: the time spent, in Mach time units
- `ru_cycles`: the cycles run by a CPU with `CONFIG_PERVASIVE_CPI`
- `ru_instructions`: the instructions retired by a CPU with `CONFIG_PERVASIVE_CPI`

At context switch, `recount_switch_thread` captures the hardware counters with `recount_snapshot` into a `struct recount_snap`.
The CPU's previous snapshot, stored in the `_snaps_percpu` per-CPU variable, is subtracted from the new one to get a delta to add to the currently-executing entity's usage structure.
The per-CPU variable is then updated with the current snapshot for the next switch.
The user/kernel transition code calls `recount_leave_user` or `recount_enter_user`, which performs the same operation, except with `recount_snapshot_speculative`.
It relies on other synchronization barriers in the transition code to provide keep the snapshot precise.
During preemption, the context switch handler attributes metrics back to the level stored in each thread.
On the boundaries of secure execution handoff, `recount_enter_secure` and `recount_leave_secure` update the current thread's level and attribute metrics back to the previous level.

Processors also track their idle time separately from the usage structure with paired calls to `recount_processor_idle` and `recount_processor_run`.
Idle time has no user component and doesn't consume instructions or cycles, so a full usage structure isn't necessary.
It stores the last update time in a 64-bit value combined with a state stored in the top two bits to determine whether the processor is currently idle or active.

A `struct recount_track` is the primary data structure found in threads, tasks, and processors.
Tracks include a `recount_usage` structure but ensures that each is updated atomically with respect to readers.

#### Track Atomicity

To ensure the accuracy of formulas involving multiple metrics, like CPI, all metrics must be updated atomically from the perspective of the reader.
A traditional locking mechanism would prevent the writer from updating the counts while readers are present, so Recount uses a sequence lock instead.
Writers make a generation count odd before updating any of the values and then set it back to even when all values are updated.
Readers wait until the generation count becomes even before trying to read the values, and if the counter changes by the time they're done reading them, it retries the read.
Since three entities need to be updated at once (thread, task, and processor), only the last update has a release barrier to publish the writes.
When reporting just user and system time, taking the sequence lock as a reader introduced unacceptable overhead.
The sequence lock doesn't need to be taken for these metrics since they're never updated simultaneously.

The coalition counters are not updated by threads switching off-CPU and are instead protected by the coalition lock while a task exits and rolls up its counters to the coalition.
Reading the counters requires holding the lock and iterating the constituent tasks, grouping their per-CPU counters into per-CPU kind ones.

#### Energy

The energy counters on ARM systems count a custom unit of energy that needs to be scaled to nanojoules.
Because this unit can be very small and may overflow a 64-bit counter, it's scaled to nanojoules during context-switch.

Unlike the other metrics, the energy counters are not sampled directly by Recount so the values cannot be tracked at user/kernel/secure granularity.

### See Also

- <doc:cpu_counters>

# XNU kernel: Compiler barriers and memory fences

XNU use of Atomics and Memory Barriers
======================================

How to use atomics and memory barriers in xnu.

Goal
----

This document discusses the use of atomics and memory barriers in XNU. It is
meant as a guide to best practices, and warns against a variety of possible
pitfalls in the handling of atomics in C.

It is assumed that the reader has a decent understanding of
the [C11 memory model](https://en.cppreference.com/w/c/atomic/memory_order)
as this document builds on it, and explains the liberties XNU takes with said
model.

All the interfaces discussed in this document are available through
the `<os/atomic_private.h>` header.

Note: Linux has thorough documentation around memory barriers
(Documentation/memory-barriers.txt), some of which is Linux specific,
but most is not and is a valuable read.

Vocabulary
----------

In the rest of this document we'll refer to the various memory ordering defined
by C11 as relaxed, consume, acquire, release, acq\_rel and seq\_cst.

`os_atomic` also tries to make the distinction between compiler **barriers**
(which limit how much the compiler can reorder code), and memory **fences**.

The dangers and pitfalls of C11's `<stdatomic.h>`
-------------------------------------------------

While the C11 memory model has likely been one of the most important additions
to modern C, in the purest C tradition, it is a sharp tool.

By default, C11 comes with two variants of each atomic "operation":

- an *explicit* variant where memory orderings can be specified,
- a regular variant which is equivalent to the former with the *seq_cst*
  memory ordering.

When an `_Atomic` qualified variable is accessed directly without using
any `atomic_*_explicit()` operation, then the compiler will generate the
matching *seq_cst* atomic operations on your behalf.

The sequentially consistent world is extremely safe from a lot of compiler
and hardware reorderings and optimizations, which is great, but comes with
a huge cost in terms of memory barriers.

It seems very tempting to use `atomic_*_explicit()` functions with explicit
memory orderings, however, the compiler is entitled to perform a number of
optimizations with relaxed atomics, that most developers will not expect.
Indeed, the compiler is perfectly allowed to perform various optimizations it
does with other plain memory accesess such as coalescing, reordering, hoisting
out of loops, ...

For example, when the compiler can know what `doit` is doing (which due to LTO
is almost always the case for XNU), is allowed to transform this code:

```c
    void
    perform_with_progress(int steps, long _Atomic *progress)
    {
        for (int i = 0; i < steps; i++) {
            doit(i);
            atomic_store_explicit(progress, i, memory_order_relaxed);
        }
    }
```

Into this, which obviously defeats the entire purpose of `progress`:

```c
    void
    perform_with_progress(int steps, long _Atomic *progress)
    {
        for (int i = 0; i < steps; i++) {
            doit(i);
        }
        atomic_store_explicit(progress, steps, memory_order_relaxed);
    }
```

How `os_atomic_*` tries to address `<stdatomic.h>` pitfalls
-----------------------------------------------------------

1. the memory locations passed to the various `os_atomic_*`
   functions do not need to be marked `_Atomic` or `volatile`
   (or `_Atomic volatile`), which allow for use of atomic
   operations in code written before C11 was even a thing.

   It is however recommended in new code to use the `_Atomic`
   specifier.

2. `os_atomic_*` cannot be coalesced by the compiler:
   all accesses are performed on the specified locations
   as if their type was `_Atomic volatile` qualified.

3. `os_atomic_*` only comes with the explicit variants:
   orderings must be provided and can express either memory orders
   where the name is the same as in C11 without the `memory_order_` prefix,
   or a compiler barrier ordering `compiler_acquire`, `compiler_release`,
   `compiler_acq_rel`.

4. `os_atomic_*` emits the proper compiler barriers that
   correspond to the requested memory ordering (using
   `atomic_signal_fence()`).

Best practices for the use of atomics in XNU
--------------------------------------------

For most generic code, the `os_atomic_*` functions from
`<os/atomic_private.h>` are the preferred interfaces.

`__sync_*`, `__c11_*` and `__atomic_*` compiler builtins should not be used.

`<stdatomic.h>` functions may be used if:

- compiler coalescing / reordering is desired (refcounting
  implementations may desire this for example).

Qualifying atomic variables with `_Atomic` or even
`_Atomic volatile` is encouraged, however authors must
be aware that a direct access to this variable will
result in quite heavy memory barriers.

The *consume* memory ordering should not be used
(See *dependency* memory order later in this documentation).

**Note**: `<libkern/OSAtomic.h>` provides a bunch of legacy
atomic interfaces, but this header is considered obsolete
and these functions should not be used in new code.

High level overview of `os_atomic_*` interfaces
-----------------------------------------------

`os_compiler_barrier(mem_order?)` provides a compiler barrier,
with an optional barrier ordering. It is implemented with C11's
`atomic_signal_fence()`. The barrier ordering argument is optional
and defaults to the `acq_rel` compiler barrier (which prevents the
compiler to reorder code in any direction around this barrier).

`os_atomic_thread_fence(mem_order)` provides a memory barrier
according to the semantics of `atomic_thread_fence()`. It always
implies the equivalent `os_compiler_barrier()` even on UP systems.

#### Init, load and store

`os_atomic_init`, `os_atomic_load` and `os_atomic_store` provide
facilities equivalent to `atomic_init`, `atomic_load_explicit`
and `atomic_store_explicit` respectively.

Note that `os_atomic_load` and `os_atomic_store` promise that they will
compile to a plain load or store. `os_atomic_load_wide` and
`os_atomic_store_wide` can be used to have access to atomic loads and store
that involve more costly codegen (such as compare exchange loops).

#### Basic RMW (read/modify/write) atomic operations

The following basic atomic RMW operations exist:

- `inc`: atomic increment (equivalent to an atomic add of `1`),
- `dec`: atomic decrement (equivalent to an atomic sub of `1`),
- `add`: atomic add,
- `sub`: atomic sub,
- `or`: atomic bitwise or,
- `xor`: atomic bitwise xor,
- `and`: atomic bitwise and,
- `andnot`: atomic bitwise andnot (equivalent to atomic and of ~value),
- `min`: atomic min,
- `max`: atomic max.

For any such operation, two variants exist:

- `os_atomic_${op}_orig` (for example `os_atomic_add_orig`)
  which returns the value stored at the specified location
  *before* the atomic operation took place
- `os_atomic_${op}` (for example `os_atomic_add`) which
  returns the value stored at the specified location
  *after* the atomic operation took place

This convention is picked for two reasons:

1. `os_atomic_add(p, value, ...)` is essentially equivalent to the C
   in place addition `(*p += value)` which returns the result of the
   operation and not the original value of `*p`.

2. Most subtle atomic algorithms do actually require the original value
   stored at the location, especially for bit manipulations:
   `(os_atomic_or_orig(p, bit, relaxed) & bit)` will atomically perform
   `*p |= bit` but also tell you whether `bit` was set in the original value.

   Making it more explicit that the original value is used is hence
   important for readers and worth the extra five keystrokes.

Typically:

```c
    static int _Atomic i = 0;

    printf("%d\n", os_atomic_inc_orig(&i)); // prints 0
    printf("%d\n", os_atomic_inc(&i)); // prints 2
```

#### Atomic swap / compare and swap

`os_atomic_xchg` is a simple wrapper around `atomic_exchange_explicit`.

There are two variants of `os_atomic_cmpxchg` which are wrappers around
`atomic_compare_exchange_strong_explicit`. Both of these variants will
return false/0 if the compare exchange failed, and true/1 if the expected
value was found at the specified location and the new value was stored.

1. `os_atomic_cmpxchg(address, expected, new_value, mem_order)` which
   will atomically store `new_value` at `address` if the current value
   is equal to `expected`.

2. `os_atomic_cmpxchgv(address, expected, new_value, orig_value, mem_order)`
   which has an extra `orig_value` argument which must be a pointer to a local
   variable and will be filled with the current value at `address` whether the
   compare exchange was successful or not. In case of success, the loaded value
   will always be `expected`, however in case of failure it will be filled with
   the current value, which is helpful to redrive compare exchange loops.

Unlike `atomic_compare_exchange_strong_explicit`, a single ordering is
specified, which only takes effect in case of a successful compare exchange.
In C11 speak, `os_atomic_cmpxchg*` always specifies `memory_order_relaxed`
for the failure case ordering, as it is what is used most of the time.

There is no wrapper around `atomic_compare_exchange_weak_explicit`,
as `os_atomic_rmw_loop` offers a much better alternative for CAS-loops.

#### os_atomic_rmw_loop

This expressive and versatile construct allows for really terse and
way more readable compare exchange loops. It also uses LL/SC constructs more
efficiently than a compare exchange loop would allow.

Instead of a typical CAS-loop in C11:

```c
    int _Atomic *address;
    int old_value, new_value;
    bool success = false;

    old_value = atomic_load_explicit(address, memory_order_relaxed);
    do {
        if (!validate(old_value)) {
            break;
        }
        new_value = compute_new_value(old_value);
        success = atomic_compare_exchange_weak_explicit(address, &old_value,
                new_value, memory_order_acquire, memory_order_relaxed);
    } while (__improbable(!success));
```

`os_atomic_rmw_loop` allows this form:

```c
    int _Atomic *address;
    int old_value, new_value;
    bool success;

    success = os_atomic_rmw_loop(address, old_value, new_value, acquire, {
        if (!validate(old_value)) {
            os_atomic_rmw_loop_give_up(break);
        }
        new_value = compute_new_value(old_value);
    });
```

Unlike the C11 variant, it lets the reader know in program order that this will
be a CAS loop, and exposes the ordering upfront, while for traditional CAS loops
one has to jump to the end of the code to understand what it does.

Any control flow that attempts to exit its scope of the loop needs to be
wrapped with `os_atomic_rmw_loop_give_up` (so that LL/SC architectures can
abort their opened LL/SC transaction).

Because these loops are LL/SC transactions, it is undefined to perform
any store to memory (register operations are fine) within these loops,
as these may cause the store-conditional to always fail.
In particular nesting of `os_atomic_rmw_loop` is invalid.

Use of `continue` within an `os_atomic_rmw_loop` is also invalid, instead an
`os_atomic_rmw_loop_give_up(goto again)` jumping to an `again:` label placed
before the loop should be used in this way:

```c
    int _Atomic *address;
    int old_value, new_value;
    bool success;

again:
    success = os_atomic_rmw_loop(address, old_value, new_value, acquire, {
        if (needs_some_store_that_can_thwart_the_transaction(old_value)) {
            os_atomic_rmw_loop_give_up({
                // Do whatever you need to do/store to central memory
                // that would cause the loop to always fail
                do_my_rmw_loop_breaking_store();

                // And only then redrive.
                goto again;
            });
        }
        if (!validate(old_value)) {
            os_atomic_rmw_loop_give_up(break);
        }
        new_value = compute_new_value(old_value);
    });
```

#### the dependency memory order

Because the C11 *consume* memory order is broken in various ways,
most compilers, clang included, implement it as an equivalent
for `memory_order_acquire`. However, its concept is useful
for certain algorithms.

As an attempt to provide a replacement for this, `<os/atomic_private.h>`
implements an entirely new *dependency* memory ordering.

The purpose of this ordering is to provide a relaxed load followed by an
implicit compiler barrier, that can be used as a root for a chain of hardware
dependencies that would otherwise pair with store-releases done at this address,
very much like the *consume* memory order is intended to provide.

However, unlike the *consume* memory ordering where the compiler had to follow
the dependencies, the *dependency* memory ordering relies on explicit
annotations of when the dependencies are expected:

- loads through a pointer loaded with a *dependency* memory ordering
  will provide a hardware dependency,

- dependencies may be injected into other loads not performed through this
  particular pointer with the `os_atomic_load_with_dependency_on` and
  `os_atomic_inject_dependency` interfaces.

Here is an example of how it is meant to be used:

```c
    struct foo {
        long value;
        long _Atomic flag;
    };

    void
    publish(struct foo *p, long value)
    {
        p->value = value;
        os_atomic_store(&p->flag, 1, release);
    }

    bool
    broken_read(struct foo *p, long *value)
    {
        /*
         * This isn't safe, as there's absolutely no hardware dependency involved.
         * Using an acquire barrier would of course fix it but is quite expensive...
         */
        if (os_atomic_load(&p->flag, relaxed)) {
            *value = p->value;
            return true;
        }
        return false;
    }

    bool
    valid_read(struct foo *p, long *value)
    {
        long flag = os_atomic_load(&p->flag, dependency);
        if (flag) {
            /*
             * Further the chain of dependency to any loads through `p`
             * which properly pair with the release barrier in `publish`.
             */
            *value = os_atomic_load_with_dependency_on(&p->value, flag);
            return true;
        }
        return false;
    }
```

There are 4 interfaces involved with hardware dependencies:

1. `os_atomic_load(..., dependency)` to initiate roots of hardware dependencies,
   that should pair with a store or rmw with release semantics or stronger
   (release, acq\_rel or seq\_cst),

2. `os_atomic_inject_dependency` can be used to inject the dependency provided
   by a *dependency* load, or any other value that has had a dependency
   injected,

3. `os_atomic_load_with_dependency_on` to do an otherwise related relaxed load
   that still prolongs a dependency chain,

4. `os_atomic_make_dependency` to create an opaque token out of a given
   dependency root to inject into multiple loads.

**Note**: this technique is NOT safe when the compiler can reason about the
pointers that you are manipulating, for example if the compiler can know that
the pointer can only take a couple of values and ditch all these manually
crafted dependency chains. Hopefully there will be a future C2Y standard that
provides a similar construct as a language feature instead.

# XNU kernel: Atomic Condition Variables for Thread Synchronization

Quickly synchronizing when multiple threads could send wakeups.

### Overview

`sched_cond_*` (see `sched_prim.h`) provides a means of optimized wake/sleep
synchronization on kernel threads. Specifically, it provides a wrapper for
`assert_wait`/`thread_block` & `thread_wake` patterns with fast paths.

### Interfaces
* `sched_cond_t` / `sched_cond_atomic_t` - Atomic condition variable type to synchronize on
* `sched_cond_init(sched_cond_t *cond)` - Initialize the atomic condition var
* `sched_cond_wait(sched_cond_t *cond, ...)` - Set state to inactive and wait for a wakeup on cond
* `sched_cond_signal(sched_cond_t *cond, ...)` - Issue a wakeup on cond for the specified thread
* `sched_cond_ack(sched_cond_t *cond)` - Acknowledge the wakeup on cond and set state to active

### Limitations of Existing Interfaces

Consider the following example of a producer-consumer relationship.

#### Producer Thread
```c
while(1) {
	...
	thread_wake_thread(..., consumer_thread); // (A)
}
```
#### Consumer Thread
```c
void work_loop_continuation()
{
	// (B)
	...
	assert_wait(...); // (C)
	thread_block(..., work_loop_continuation); // (D)
}
```

This scheme has two key inefficiences:
1. Multiple calls to wake the consumer thread (A) may be made before the consumer_thread has awoken.
   This results in precious CPU cycles being spent in (A) to wake the thread despite the fact that
   it has already been queued.
2. If in the time since waking (B) and blocking (D), the consumer thread has been sent a wakeup (A),
   the thread will still yield (D), thus spending precious CPU cycles setting itself up to block only
   to be immediately queued once more.

### Example Usage

`sched_cond_t` and its functions provide fast paths for (1) and (2) by wrapping `thread_wake_thread` and
`assert_wait/thread_block` with atomic bit operations.

Using these enhancements, the previous example can be revised to:

#### Producer Thread
```c
while(1) {
	...
	sched_cond_signal(&my_cond, ...); // (E)
}
```
#### Consumer Thread
```c
void work_loop_continuation()
{
	sched_cond_ack(&my_cond); // (F)
	while (1) {
		...
		sched_cond_wait(&my_cond, ..., work_loop_continuation); // (G)
	}
}
```

In this example, the producer thread signals the consumer (E), resulting in an explicit wake (A) iff the consumer is
not awake and has not already been issued an un-acked wakeup. Conversely, the consumer acks the wakeup (F) once awake,
signalling that it is active and clearing the queued wakeup. Once done with its consumption it attempts to wait on the
cond (G), signalling that it is inactive and checking for any wakeups that have been issued since the last ack (F).
If a wakeup has been issued, the consumer immediately acks the wakeup and returns to re-enter the work loop. Else,
it will block as in (D).

#### On acknowledging wakeups

One may note that the adoption of `sched_cond_*` involves adding an additional step (ack) to the consumers work loop. This
step is critical for two reasons.

1. Wakeups can be coalesced without potential loss of data. By ack-ing the wakeup *prior* to doing work, wakeups
    that are issued while the thread is active are guaranteed to be observed because the consumer will check for wakeups since the
    last ack before giong to sleep.
2. Wakeups need not explicitly `thread_wake` the consumer thread if it is already awake. This is because the consumer thread will not
    block if it observes a wakeup has been issued while it was awake.

# XNU kernel: String handling in xnu

xnu implements most POSIX C string functions, including the inherited subset of
standard C string functions. Unfortunately, poor design choices have made many
of these functions, including the more modern `strl` functions, confusing or
unsafe. In addition, the advent of -fbounds-safety support in xnu is forcing
some string handling practices to be revisited. This document explains the
failings of POSIX C string functions, xnu's `strbuf` functions, and their
intersection with the -fbounds-safety C extension.

### The short-form guidance

* Use `strbuf*` when you have the length for all the strings;
* use `strl*` when you have the length of _one_ string, and the other is
  guaranteed to be NUL-terminated;
* use `str*` when you don't have the length for any of the strings, and they
  are all guaranteed to be NUL-terminated;
* stop using `strn*` functions.

### Replacing strncmp

`strncmp` is always wrong with -fbounds-safety, and it's unavailable as a
result. Given `strcmp(first, secnd, n)`, you need to know the types of `first`
and `secnd` to pick a replacement. Choose according to this table:

| strncmp(first, secnd, n) | __null_terminated first   | __indexable first               |
| ------------------------ | ------------------------- | ------------------------------- |
| __null_terminated secnd  | n/a                       | strlcmp(first, secnd, n1)       |
| __indexable secnd        | strlcmp(secnd, first, n2) | strbufcmp(first, n1, secnd, n2) |

Using `strncmp` with two NUL-terminated strings is uncommon and it has no
direct replacement. The first person who needs to use -fbounds-safety in a file
that does this might need to write the string function.

If you try to use `strlcmp` and you get a diagnostic like this:

> passing 'const char *__indexable' to parameter of incompatible type
> 'const char *__null_terminated' is an unsafe operation ...

then you might need to swap the two string arguments. `strlcmp` is sensitive to
the argument order: just like for `strlcpy`, the indexable string goes first.

## The problems with string functions

POSIX/BSD string handling functions come in many variants:

* `str` functions (strlen, strcat, etc), unsafe for writing;
* `strn` functions (strnlen, strncat, etc), unsafe for writing;
* `strl` functions (strlcpy, strlcat, etc), safe but easily misunderstood.

`str` functions for writing (`strcpy`, `strcat`, etc) are **all** unsafe
because they don't care about the bounds of the output buffer. Most or all of
these functions have been deprecated or outright removed from xnu. You should
never use `str` functions to write to strings. Functions that simply read
strings (`strlen`, `strcmp`, `strchr`, etc) are generally found to be safe
because there is no confusion that their input must be NUL-terminated and there
is no danger of writing out of bounds (out of not writing at all).

`strn` functions for writing (`strncpy`, `strncat`, etc) are **all** unsafe.
`strncpy` doesn't NUL-terminate the output buffer, and `strncat` doesn't accept
a length for the output buffer. **All** new string buffers should include space
for a NUL terminator. `strn` functions for reading (`strncmp`, `strnlen`) are
_generally_ safe, but `strncmp` can cause confusion over which string is bound
by the given size. In extreme cases, this can create information disclosure
bugs or stability issues.

`strl` functions, from OpenBSD, only come in writing variants, and they always
NUL-terminate their output. This makes the writing part safe. (xnu adds `strl`
comparison functions, which do no writing and are also safe.) However, these
functions assume the output pointer is a buffer and the input is a NUL-
terminated string. Because of coexistence with `strn` functions that make no
such assumption, this mental model isn't entirely adopted by many users. For
instance, the following code is buggy:

```c
char output[4];
char input[8] = "abcdefgh"; /* not NUL-terminated */
strlcpy(output, input, sizeof(output));
```

`strlcpy` returns the length of the input string; in xnu's implementation,
literally by calling `strlen(input)`. Even though only 3 characters are written
to `output` (plus a NUL), `input` is read until reaching a NUL character. This
is always a problem from the perspective of memory disclosures, and in some
cases, it can also lead to stability issues.

`strlcpy_ret` is a convenience wrapper around `strlcpy`, which returns
a `__null_terminated` pointer to the output string instead of the length of the input string.
Similarly to `strlcpy`, the `strlcpy_ret` will search for the NUL character
in the input string.

## Changes with -fbounds-safety

When enabling -fbounds-safety, character buffers and NUL-terminated strings are
two distinct types, and they do not implicitly convert to each other. This
prevents confusing the two in the way that is problematic with `strlcpy`/`strlcpy_ret`,
for instance. However, it creates new problems:

* What is the correct way to transform a character buffer into a NUL-terminated
  string?
* When -fbounds-safety flags that the use of a string function was improper,
  what is the solution?

The most common use of character buffers is to build a string, and then this
string is passed without bounds as a NUL-terminated string to downstream users.
-fbounds-safety and XNU enshrine this practice with the following additions:

* `tsnprintf`: like `snprintf`, but it returns a NUL-terminated string;
* `strbuf` functions, explicitly accepting character buffers and a distinct
  count for each:
  * `strbuflen(buffer, length)`: like `strnlen`;
  * `strbufcmp(a, alen, b, len)`: like `strcmp`;
  * `strbufcasecmp(a, alen, b, blen)`: like `strcasecmp`;
  * `strbufcpy(a, alen, b, blen)`: like `strlcpy` but returns `a` as a NUL-
    terminated string;
  * `strlcpy_ret(dst, src, n)`: like `strlcpy`, but returns `dst` as a NUL-
    terminated string;
  * `strbufcat(a, alen, b, blen)`: like `strlcat` but returns `a` as a NUL-
    terminated string;
* `strl` (new) functions, accepting _one_ character buffer of a known size and
  _one_ NUL-terminated string:
  * `strlcmp(a, b, alen)`: like `strcmp`;
  * `strlcasecmp(a, b, alen)`: like `strcasecmp`.

`strbuf` functions additionally all have overloads accepting character arrays
in lieu of a pointer+length pair: `strbuflen(array)`, `strbufcmp(a, b)`,
`strbufcasecmp(a, b)`, `strbufcpy(a, b)`, `strbufcat(a, b)`.

If the destination array of `strbufcpy` or `strbufcat` has a size of 0, they
return NULL without doing anything else. Otherwise, the destination is always
NUL-terminated and returned as a NUL-terminated string pointer.

While you are modifying a string, you should reference its data as some flavor
of indexable pointer, and only once you're done should you convert it to a
NUL-terminated string. NUL-terminated character pointers are generally not
suitable for modifications as bounds are determined by contents. Overwriting
any NUL character found through a `__null_terminated` pointer access will result
in a trap. For instance:

```c
void my_string_consuming_func(const char *);

// lots of __unsafe!
char *__null_terminated my_string = __unsafe_forge_null_terminated(
  kalloc_data(my_string_size, Z_WAITOK));
memcpy(
  __unsafe_forge_bidi_indexable(void *, my_string, my_string_size),
  my_data,
  my_string_size);
my_string_consuming_func(my_string);
```

This code converts the string pointer to a NUL-terminated string too early,
while it's still being modified. Keeping my_string a `__null_terminated` pointer
while it's being modified leads to more forging, which has more chances of
introducing errors, and is less ergonomic. Consider this instead:

```c
void my_string_consuming_func(const char *);

char *my_buffer = kalloc_data(my_string_size, Z_WAITOK);
const char *__null_terminated finished_string =
  strbufcpy(my_buffer, my_string_size, my_data, my_string_size);
my_string_consuming_func(finished);
```

This example has two views of the same data: `my_buffer` (through which the
string is being modified) and `finished_string` (which is `const` and
NUL-terminated). Using `my_buffer` as an indexable pointer allows you to modify
it ergonomically, and importantly, without forging. You turn it into a
NUL-terminated string at the same time you turn it into a `const` reference,
signalling that you're done making changes.

With -fbounds-safety enabled, you should structure the final operation modifying
a character array such that you get a NUL-terminated view of it. For instance,
this plain C code:

```c
char thread_name[MAXTHREADNAMESIZE];
(void) snprintf(thread_name, sizeof(thread_name),
        "dlil_input_%s", ifp->if_xname);
thread_set_thread_name(inp->dlth_thread, thread_name);
```

becomes:

```c
char thread_name_buf[MAXTHREADNAMESIZE];
const char *__null_terminated thread_name;
thread_name = tsnprintf(thread_name_buf, sizeof(thread_name_buf),
        "dlil_input_%s", ifp->if_xname);
thread_set_thread_name(inp->dlth_thread, thread_name);
```

Although `tsnprintf` and `strbuf` functions return a `__null_terminated`
pointer to you for convenience, not all use cases are resolved by calling
`tsnprintf` or `strbufcpy` once. As a quick reference, with -fbounds-safety
enabled, you can use `__unsafe_null_terminated_from_indexable(p_start, p_nul)`
to convert a character array to a `__null_terminated` string if you need to
perform more manipulations. (`p_start` is a pointer to the first character, and
`p_nul` is a pointer to the NUL character in that string.) For instance, if you
build a string with successive calls to `scnprintf`, you would use
`__unsafe_null_terminated_from_indexable` at the end of the sequence to get your
NUL-terminated string pointer.

Occasionally, you need to turn a NUL-terminated string back into "char buffer"
(usually to interoperate with copy APIs that need a pointer and a byte count).
When possible, it's advised to use APIs that copy NUL-terminated pointers (like
`strlcpy`). Otherwise, convert the NUL-terminated string to an indexable buffer
using `__null_terminated_to_indexable` (if you don't need the NUL terminator to
be in bounds of the result pointer) or `__unsafe_null_terminated_to_indexable`
(if you need it). Also keep in mind that in code which pervasively deals with
buffers that have lengths and some of them happen to also be NUL-terminated
strings, it could be simply more convenient to keep string buffers in some
flavor of indexable pointers instead of having conversions from and to
NUL-terminated strings.

## I have a choice between strn, strl, strbuf. Which one do I use?

You might come across cases where the same function in different families would
seem like they all do the trick. For instance:

```c
struct foo {
    char buf1[10];
    char buf2[16];
};

void bar(struct foo *f) {
    /* how do I test whether buf1 and buf2 contain the same string? */
    if (strcmp(f->buf1, f->buf2) == 0) { /* ... */ }
    if (strncmp(f->buf1, f->buf2, sizeof(f->buf1)) == 0) { /* ... */ }
    if (strlcmp(f->buf1, f->buf2, sizeof(f->buf1)) == 0) { /* ... */ }
    if (strbufcmp(f->buf1, f->buf2) == 0) { /* ... */ }
}
```

Without -fbounds-safety, these all work the same, but when you enable it,
`strbufcmp` could be the only one that builds. If you do not have the privilege
of -fbounds-safety to guide you to the best choice, as a rule of thumb, you
should prefer APIs in the following order:

1. `strbuf*` APIs;
2. `strl*` APIs;
3. `str*` APIs.

That is, to implement `bar`, you have a choice of `strcmp`, `strncmp` and
`strbufcmp`, and you should prefer `strbufcmp`.

`strn` functions are **never** recommended. You should use `strbuflen` over
`strnlen` (they do the same thing, but having a separate `strbuflen` function
makes the guidance to avoid `strn` functions easier), and you should use
`strbufcmp`, `strlcmp` or even `strcmp` over `strncmp` (depending on whether
you know the length of each string, of just one, or of neither).

# XNU kernel: Clutch Scheduler

The intra-cluster thread scheduling design.

### Background

The XNU kernel runs on a variety of platforms with strong requirements for being dynamic and efficient. It needs to deliver on a wide range of requirements; from quick access to CPU for latency sensitive workloads (eg. UI interactions, multimedia recording/playback) to starvation avoidance for lower priority batch workloads (eg. photos sync, source compilation). The traditional Mach scheduler attempts to achieve these goals by expecting all threads in the system to be tagged with a priority number and treating high priority threads as interactive threads and low priority threads as batch threads. It then uses a timesharing model based on priority decay to penalize threads as they use CPU to achieve fairshare and starvation avoidance. This approach however loses the relationship between threads and higher level user workloads, making it impossible for the scheduler to reason about the workload as a whole which is what the end user cares about. One artifact of this thread based timesharing approach is that threads at the same priority level are treated similarly irrespective of which user workload they are servicing, which often leads to non-optimal decisions. It ultimately leads to priority inflation across the platform with individual subsystems raising their priority to avoid starvation and timesharing with other unrelated threads. The traditional thread level scheduling model also suffers from the following issues:

* **Inaccurate accounting**: CPU accounting at the thread level incentivizes creating more threads on the system. Also in the world of GCD and workqueues where threads are created and destroyed rapidly, thread level accounting is inaccurate and allows excessive CPU usage.
* **Poor isolation**: In the Mach scheduler, timesharing is achieved by decaying the priority of threads depending on global system load. This property could lead to a burst of activity at the same or lower priority band causing decay for the App/UI thread leading to poor performance and responsiveness. The scheduler offers very limited isolation between threads working on latency sensitive UI workloads and threads performing bulk non-latency sensitive operations.

The clutch scheduler is the timesharing algorithm for threads on a single cluster. The **Edge scheduler** extends on the clutch scheduler design to support multiple clusters of different performance and efficiency charecterstics. The Edge scheduler uses the clutch timesharing per cluster and adds other multi-cluster features such as thread placement, migration, round-robining etc.

### Clutch Scheduler Design

In order to reason about higher level user workloads, the clutch scheduler schedules groups of threads instead of individual threads. Breaking away from the traditional single-tier scheduling model, it implements a hierarchical scheduler which makes optimal decisions at various thread grouping levels. The hierarchical scheduler, as its implemented today, has 3 levels:

* Scheduling Bucket Level
* Thread Group Level
* Thread Level

#### Scheduling Bucket Level

The highest level is the scheduling bucket level which decides which class of threads should be picked for execution. The kernel maintains a notion of scheduling bucket per thread which are defined based on the base/scheduling priority of the threads. These scheduling buckets roughly map to the QoS classes used by the OS runtime to define performance expectations for various pieces of work. All runnable threads with the same scheduling bucket are represented by a single entry at this level. These entries are known as *root buckets* throughout the implementation. The goal of this level is to provide low latency access to the CPU for high QoS classes while ensuring starvation avoidance for the low QoS classes. This level also maintains separate root buckets for threads bounded to this hierarchy and cluster which allows the scheduler to timeshare effectively between bounded and unbounded threads at various QoS levels.

**Implementation**

The scheduling bucket level uses an Earliest Deadline First (EDF) algorithm to decide which root bucket should be selected next for execution. Each root bucket with runnable threads is represented as an entry in a priority queue which is ordered by the bucket's deadline. The bucket selection algorithm simply selects the root bucket with the earliest deadline in the priority queue. The deadline for a root bucket is calculated based on its first-runnable timestamp and its **Worst Case Execution Latency (WCEL)** value which is pre-defined for each bucket. The WCEL values are picked based on the decay curve followed by the Mach timesharing algorithm to allow the system to function similar to the existing scheduler from a higher level perspective.

```
static uint32_t sched_clutch_root_bucket_wcel_us[TH_BUCKET_SCHED_MAX] = {
        SCHED_CLUTCH_INVALID_TIME_32,                   /* FIXPRI */
        0,                                              /* FG */
        37500,                                          /* IN (37.5ms) */
        75000,                                          /* DF (75ms) */
        150000,                                         /* UT (150ms) */
        250000                                          /* BG (250ms) */
};
```

Whenever a root bucket transitions from non-runnable to runnable, its deadline is set to `(now + WCEL[bucket])`. This ensures that the bucket would be scheduled at WCEL[bucket] even in a heavily loaded system. Once the root bucket is picked for execution, its deadline is pushed by WCEL[bucket] into the future. This basic implementation of EDF suffers from one major issue. In a heavily loaded system, it is possible that the higher buckets have used up enough CPU in the recent past such that they slip behind the lower buckets in deadline order. Now, if a small burst of user-critical workload shows up, a high bucket has to wait for the lower buckets to run before it can get CPU which might lead to performance issues. In order to address that, the bucket level scheduler implements a root bucket "warp" mechanism. Each bucket is provided a warp value which is refreshed whenever the bucket is selected due to its deadline expiring.

```
static uint32_t sched_clutch_root_bucket_warp_us[TH_BUCKET_SCHED_MAX] = {
        SCHED_CLUTCH_INVALID_TIME_32,                   /* FIXPRI */
        8000,                                           /* FG (8ms)*/
        4000,                                           /* IN (4ms) */
        2000,                                           /* DF (2ms) */
        1000,                                           /* UT (1ms) */
        0                                               /* BG (0ms) */
};
```
The root bucket selection logic finds the earliest deadline bucket and then checks if there are any higher (in natural priority order) buckets that have warp remaining. If there is such a higher bucket, it would select that bucket and effectively open a warp window. During this warp window the scheduler would continue to select this warping bucket over lower priority buckets. Once the warping bucket is drained or the warp window expires, the scheduler goes back to scheduling buckets in deadline order. This mechanism provides a bounded advantage to higher level buckets to allow them to remain responsive in the presence of bursty workloads.

The `FIXPRI` bucket is special cased since it contains extremely latency sensitive threads. Since the priority range for `FIXPRI (aka AboveUI)` and `FG Timeshare` buckets overlap, it is important to maintain some native priority order between those buckets. The policy implemented here is to compare the highest clutch buckets of both buckets; if the Above UI bucket is higher, schedule it immediately, otherwise fall through to the deadline based scheduling as described above. The implementation allows extremely low latency CPU access for Above UI threads while supporting the use case of high priority timeshare threads contending with lower priority fixed priority threads which is observed in some media workloads. Since the timeshare bucket will eventually drop in priority as it consumes CPU, this model provides the desired behavior for timeshare threads above UI.

When the EDF algorithm selects a low QoS root bucket even when a higher QoS root bucket is runnable due to deadline ordering, the root bucket selection algorithm marks the low root bucket as being in "starvation avoidance mode" and opens a "starvation avoidance window" equal to `thread_quantum[bucket]`. During this window all root bucket selections will pick the starved root bucket. This starvation avoidance window ensures that starved root buckets get a fair shot at draining the lower QoS threads even during heavy contention from higher priority threads.

The EDF algorithm is the best choice for this level due to the following reasons:

* Deadline based scheduling allows the scheduler to define strict bounds on worst case execution latencies for all scheduling buckets.
* The EDF algorithm is dynamic based on bucket runnability and selection. Since all deadline updates are computationally cheap, the algorithm can maintain up-to-date information without measurable overhead.
* It achieves the goals of maintaining low scheduling latency for high buckets and starvation avoidance for low buckets efficiently.
* Since the bucket level scheduler deals with a fixed small number of runnable buckets in the worst case, it is easy to configure in terms of defining deadlines, warps etc.

#### Thread Group Level

The second level is the “thread group” level which decides which thread group within a QoS bucket should be selected next for execution. Thread groups  represent a collection of threads working on behalf of a specific workload. The goal of this level is to share the CPU among various user workloads with preference to interactive applications over compute-intensive batch workloads.

**Implementation**

The thread group level implements a variation of the FreeBSD ULE scheduler to decide which thread group should be selected next for execution. Each thread group with runnable threads within a QoS bucket is represented using by `struct sched_clutch_bucket_group`. For multi-cluster platforms, the `sched_clutch_bucket_group` represents threads enqueued on all clusters on the platform. The clutch bucket group maintains the CPU utilization history, runnable history and some timesharing information for the next level scheduler.

The clutch bucket group has an entry to represent runnable threads for the thread group per cluster on the platform. This entry is the `sched_clutch_bucket` and this level of the algorithm is trying to find the best clutch bucket to schedule on each root hierarchy. Each clutch bucket with runnable threads is represented as an entry in a runqueue which is ordered by clutch bucket priorities. The clutch bucket selection algorithm simply selects the clutch bucket with the highest priority in the clutch bucket runqueue. The priority calculation for the clutch buckets is based on the following factors:

* **Highest runnable thread in the clutch bucket**: The clutch bucket maintains a priority queue which contains threads ordered by their promoted or base priority (whichever property made the thread eligible to be part of that clutch bucket). It uses the highest of these threads to calculate the base priority of the clutch bucket. The use of both base and sched priority allows the scheduler to honor priority differences specified from userspace via SPIs, priority boosts due to priority inheritance mechanisms like turnstiles and other priority affecting mechanisms outside the core scheduler.
* **Interactivity score**: The scheduler calculates an interactivity score based on the ratio of voluntary blocking time and CPU usage time for the clutch bucket group as a whole. This score allows the scheduler to prefer highly interactive thread groups over batch processing compute intensive thread groups.

The clutch bucket group maintains a few metrics to allow calculation of the interactivity score for the thread group:

* **Clutch Bucket Group Blocked Time**: Maintains the amount of time no threads were runnable for the clutch bucket group.
* **Clutch Bucket Group Pending Time**: Maintains the amount of time threads were pending execution for this clutch bucket group. This value is reset as soon as one of the threads of the clutch bucket group is executed.
* **Clutch Bucket Group CPU Time**: Maintains the CPU time used by all threads of this clutch bucket group.

The interactivity score based algorithm is well suited for this level due to the following reasons:

* It allows for a fair sharing of CPU among thread groups based on their recent behavior. Since the algorithm only looks at recent CPU usage history, it also adapts to changing behavior quickly.
* Since the priority calculation is fairly cheap, the scheduler is able to maintain up-to-date information about all thread groups which leads to more optimal decisions.
* Thread groups provide a convenient abstraction for groups of threads working together for a user workload. Basing scheduling decisions on this abstraction allows the system to make interesting choices such as preferring Apps over daemons which is typically better for system responsiveness.

The clutch bucket runqueue data structure allows the clutch buckets to be inserted at the head of the queue when threads from that clutch bucket are pre-empted. The runqueues also rotate the clutch bucket to the end of the runqueue at the same priority level when a thread is selected for execution from the clutch bucket. This allows the system to round robin efficiently among thread groups at the same priority value especially on highly contended low CPU systems.

#### Thread Level

At the lowest level the scheduler decides which thread within a clutch bucket should be selected next for execution. Each runnable thread in the clutch bucket is represented as an entry in a runqueue which is organized based on the `sched_pri` of threads. The thread selection algorithm simply selects the highest priority thread in the runqueue. The `sched_pri` calculation for the threads is based on the traditional Mach scheduling algorithm which uses load & CPU usage to decay priority for a thread. The thread decay model is more suited at this level as compared to the global scheduler because the load calculation only accounts for threads in the same clutch bucket group. Since all threads in the same clutch bucket group belong to the same thread group and scheduling bucket, this algorithm provides quick CPU access for latency sensitive threads within the clutch bucket group without impacting other non-related threads in the system.

**Implementation**

The thread level scheduler implements the Mach timesharing algorithm to decide which thread within the clutch bucket should be selected next for execution. All runnable threads in a clutch bucket are inserted into the runqueue based on the `sched_pri`. The scheduler calculates the `sched_pri` of the threads in a clutch bucket group based on the number of runnable threads in the clutch bucket group and the CPU usage of individual threads. The load information is updated every scheduler tick and the threads use this information for priority decay calculation as they use CPU. The priority decay algorithm attempts to reward bursty interactive threads and penalize CPU intensive threads. Once a thread is selected for running, it is assigned a quantum which is based on the scheduling bucket it belongs to. The quanta for various buckets are defined statically as:

```
static uint32_t sched_clutch_thread_quantum_us[TH_BUCKET_SCHED_MAX] = {
        10000,                                          /* FIXPRI (10ms) */
        10000,                                          /* FG (10ms) */
        8000,                                           /* IN (8ms) */
        6000,                                           /* DF (6ms) */
        4000,                                           /* UT (4ms) */
        2000                                            /* BG (2ms) */
};
```

The per-bucket thread quantum allows the scheduler to bound the worst case execution latency for a low priority thread which has been starved by higher priority threads.

### Scheduler Priority Calculations

#### Root Priority Calculation

The scheduler maintains a root level priority for the hierarchy in order to make decisions regarding pre-emptions and thread selection. The root priority is updated as threads are inserted/removed from the hierarchy. The root level also maintains the urgency bits to help with pre-emption decisions. Since the root level priority/urgency is used for pre-emption decisions, it is based on the threads in the hierarchy and is calculated as follows:

```
Root Priority Calculation:
* If AboveUI bucket is runnable,
*     Compare priority of AboveUI highest clutch bucket (CBUI) with Timeshare FG highest clutch bucket (CBFG)
*     If pri(CBUI) >= pri(CBFG), select CBUI
* Otherwise find the (non-AboveUI) highest priority root bucket that is runnable and select its highest clutch bucket
* Find the highest priority (promoted or base pri) thread within that clutch bucket and assign that as root priority

Root Urgency Calculation:
* On thread insertion into the hierarchy, increment the root level urgency based on thread's sched_pri
* On thread removal from the hierarchy, decrement the root level urgency based on thread's sched_pri

```

#### Root Bucket Priority Calculation

The root bucket priority is simply the deadline of the root bucket which is calculated by adding the WCEL of the bucket to the timestamp of the root bucket becoming runnable.

```
root-bucket priority = now + WCEL[bucket]
```

#### Clutch Bucket Priority Calculation

As mentioned earlier, the priority value of a clutch bucket is calculated based on the highest runnable thread and interactivity score. The actual calculation algorithm is as follows:

```
* Find the highest runnable thread (promoted or basepri) in the clutch bucket (maxpri)
* Calculate the ratio of CPU blocked and CPU used for the clutch bucket.
*      If blocked > used, assign a score (interactivity_score) in the higher range.
*      Else, assign a score (interactivity_score) in the lower range.
* clutch-bucket priority = maxpri + interactivity_score
```

#### Thread Priority Calculation

The thread priority calculation is based on the Mach timesharing algorithm. It is calculated in the following manner:

```
* Every scheduler tick, snapshot the load for the clutch bucket
* Use the load value to calculate the priority shift values for all threads in the clutch bucket
* thread priority = base priority - (thread CPU usage >> priority shift)
```

### Edge Scheduler Design

The Edge scheduler implements all the necessary features needed for scheduling on multi-cluster asymmetric platforms. On each cluster, it uses the clutch scheduler timesharing design described above. In terms of thread placement and load balancing, the Edge scheduler represents the machine as a graph where each node is a compute cluster and the directional edges describe the likelihood of migrating threads from one cluster to another. The Edge scheduler works closely with the performance controller to define

#### Edge Scheduler System Goals

* The system should be **compact**. Limit small-width workload threads to a single cluster as much as possible. A few reasons why this property is essential:
	* Better LLC usage.
	* Improved performance from avoid expensive inter-cluster, inter-die cache fills
	* Power gate or power down unused ACCs
* **Rapidly open up clusters** if the workload can use them (e.g., for parallelism, to mitigate passenger effects) for the following reasons:
	* No dark silicon
	* Efficiency cores offer meaningful performance uplift for benchmarks as well as throughput-oriented workloads.
* Allow **low latency access to CPU** for high QoS work. This property ensures that the high QoS threads experience low scheduling latency under heavy CPU contention as well.
* **Migrate "down" only**. Threads should migrate to clusters where execution efficiency won’t be significantly worse. This might be a reason to open up new clusters (in contrast to the first system goal of keeping the system compact).
* Manage **passenger effects**. When the desired performance of workloads sharing a cluster begins to diverge, some will pay a “passenger tax”. In those cases, it is desirable to split up the workloads to ensure the most efficient execution on the platform.
* Adapt to **rapidly changing workload widths**.

When the scheduler and performance controller for Skye (the first AMP platform) were being designed, much of the emphasis was placed on delineating work across E-cores and P-cores. Concepts such as thread groups, asymmetric spill & steal, etc. were invented to efficiently exploit this performance & energy efficiency heterogeneity in the hardware. However the same concepts largely apply to a platform with several homogenous clusters and heterogenous clusters with independent DVFM domains as well.

#### Edge Scheduler Thread Placement Strategy

The Edge scheduler uses **per-thread group recommendations** from the performance controller and **per-cluster runqueues** in the scheduler. The design aims to provide the performance controller with the ability to influence the width of the system (in terms of number of clusters), while retaining the scheduler's ability to go wide in the event of a thread storm.

##### Thread Group Cluster Recommendations

The scheduler expects the performance controller to specify a cluster recommendation for each thread group. To allow finer grained thread placement, the Edge scheduler allows the performance controller to specify a preferred cluster per QoS within the thread group i.e. per sched\_clutch\_bucket\_group. The ability to prefer specific clusters rather than cluster types allows the performance controller to implement passenger tax reduction policies and co-locate workloads which expect similar performance charecterstics.

When a thread becomes runnable, the scheduler looks at the preferred cluster recommendation of the sched\_clutch\_bucket_group it belongs to and uses that as  the starting decision point for thread placement. If the preferred cluster is idle or running lower QoS workloads, the scheduler simply selects the preferred cluster for enqueing the thread. Otherwise, the scheduler uses the thread migration strategy described in the next section.

When the performance controller changes the preferred cluster for a sched\_clutch\_bucket\_group, the Edge scheduler also provides an option to migrate the running and runnable threads for that group immediately (as opposed to the next scheduling point where the preferred cluster will be re-evaluated). The performance controller can use this feature to change recommendations for latency sensitive workloads from efficient to performance clusters and ensure that the workload threads get placed on the newly preferred cluster immediately.

##### Thread Migration Strategy

In order to choose a cluster & processor for a runnable thread, the edge scheduler uses the preferred cluster for the thread's sched\_clutch\_bucket_group. If the preferred cluster is idle or running lower QoS workloads, the scheduler simply selects the preferred cluster for enqueing the thread. Otherwise, the scheduler evaluates the outgoing edges from the preferred cluster for migration decisions.

**Edge Scheduler Edge Matrix**

The Edge scheduler maintains a thread migration graph for each QoS level, where each node in the graph represents a cluster and each directed edge represents the likelihood of migrating threads (of the QoS) across that edge. Each graph edge encodes the following attributes:

```
typedef union sched_clutch_edge {
        struct {
                uint32_t
                /* boolean_t */ sce_migration_allowed : 1,
                /* boolean_t */ sce_steal_allowed     : 1,
                                _reserved             : 30;
                uint32_t        sce_migration_weight;
        };
        uint64_t sce_edge_packed;
} sched_clutch_edge;
```
The `sce_migration_allowed` & `sce_steal_allowed` flags indicate if threads are allowed to be migrated & stolen across the edge. The `sce_migration_weight` is a measure of the scheduling latency delta that should exist between the source and destination nodes (i.e. clusters) for the thread to be migrated. The per-cluster scheduling latency metric is described in the next section.

The performance controller can update the weights and properties of the edge matrix dynamically to change the width of the system for performance and efficiency reasons.

**Edge Scheduler Cluster Scheduling Latency Metric**

The Edge scheduler maintains a per-cluster scheduling latency metric which indicates the latency for a thread of a given QoS to get on core on the cluster. The metric has its roots in queueing delay algorithms and calculates the amount of time it would take for a newly runnable thread to get picked by a core on the cluster. The scheduling latency metric is calculated using the following formula:

```
Scheduling-Latency(QoS) = Cumulative Higher QoS Load(QoS) * Avg. Execution Latency(QoS)
```
* Cumulative Higher QoS Load: The cumulative higher QoS load metric calculates the number of runnable and running threads of a higher or equal QoS that are enqueued or running on the cluster. This measures the number of threads that are ahead of the newly made runnable thread in terms of getting a chance to execute on the cluster.
* Avg. Execution Latency: The avg execution latency metric tracks the average execution latency of threads at a particular QoS. This value tracks the amount of work threads at this QoS typically do before blocking or context switching.

Both metrics are maintained as an exponentially moving weighted average to make sure they capture the recent behavior of the threads on the system. The per-cluster scheduling latency metric is used to decide thread placement based on the following algorithm:

```
* On thread becoming runnable, get the scheduling latency metric for the thread's QoS and preferred cluster (as specified by CLPC)
* If preferred cluster scheduling latency is 0, return preferred cluster
* Otherwise, for each cluster which is not the preferred cluster,
*    Calculate the scheduling latency metric for the cluster and the thread's QoS
*    If scheduling latency metric is 0, return cluster
*    Otherwise, calulate the scheduling latency delta between the cluster and the preferred cluster
*    If delta is less than the edge weight between preferred cluster and cluster, continue
*    Otherwise, if delta is greater than largest delta, store delta as largest delta
* Return cluster with largest scheduling latency delta
```

The order of cluster iteration in the algorithm above specifically picks homogeneous clusters before asymmetric clusters to ensure the threads migrate to idle clusters with similar performance characteristics before asymmetric idle clusters.

##### Thread Stealing/Rebalancing Strategy

The `SCHED(steal_thread)` scheduler callout is invoked when the processor does not find any thread for execution in its runqueue. The aim of the steal operation is to find other threads running/runnable in other clusters which should be executed here. If the steal callout does not return a thread, the `thread_select()` logic calls `SCHED(processor_balance)` callout which is supposed to IPI other CPUs to rebalance threads and idle out the current CPU waiting for the IPI'ed thread to reschedule the thread onto this CPU.

**Edge Scheduler Foreign Threads**

The Edge scheduler identifies clutch buckets (and correspondingly the threads in the clutch bucket) as foreign when these clutch buckets are enqueued on a cluster which are asymmetric from the preferred cluster of the thread group. The foreign clutch buckets are part of the regular hierarchy of the clutch root but are also linked in a special "foreign" priority queue maintained at the root. This foreign priority queue allows other clusters to easily rebalance threads from asymmetric clusters when they run out of threads in their local hierarchy runqueue.

**Edge scheduler steal implementation**

The edge scheduler implements the steal operation via `sched_edge_processor_idle()`. This routine tries to do the following operations in order:

```
* (1) Find foreign runnnable threads in non-native cluster runqueues (sched_edge_foreign_runnable_thread_remove())
* (2) Steal a runnable thread from a native cluster runqueue (sched_edge_steal_thread())
* (3) Check if foreign threads are running on the non-native clusters (sched_edge_foreign_running_thread_available())
*     If available, return THREAD_NULL for the steal callout and perform rebalancing as part of SCHED(processor_balance) i.e. sched_edge_balance()
* (4) Steal a thread from another cluster based on sce_steal_allowed & cluster loads (sched_edge_steal_thread())
```
The policy of doing these operations in this specific order is chosen to ensure that threads are not runnable or executing on cluster types which are different from its preferred cluster type. If no such thread is found, then the scheduler aims to reduce the load on other clusters by stealing threads from them.

**Edge scheduler rebalance operation**

If `SCHED(steal_thread)` did not return a thread for the processor, it indicates that the processor found a thread running on a "foreign" cluster and would like to rebalance it onto itself. The implementation (`sched_edge_balance()`) sends an IPI to the foreign CPU, idles itself and waits for the foreign CPU to rebalance the thread on this idle CPU.

##### Cluster Shared Resource Threads Management

The Edge scheduler attempts to load balance cluster shared resource intensive threads across clusters in order to reduce contention on the shared resources. It achieves that by maintaining the runnable and running shared resource load on each cluster and balancing the load across multiple clusters. The current implementation for cluster shared resource load balancing looks at the per-cluster load at thread runnable time to enqueue the thread in the appropriate cluster.

**Cluster shared resource thread scheduling policy**

The threads for shared resources can be scheduled using one of the two policies:

* EDGE\_SHARED\_RSRC\_SCHED\_POLICY\_RR
This policy distributes the threads so that they spread across all available clusters irrespective of type. The idea is that this scheduling policy will put a shared resource thread on each cluster on the platform before it starts doubling up on clusters.
* EDGE\_SHARED\_RSRC\_SCHED\_POLICY\_NATIVE\_FIRST
This policy distributes threads so that the threads first fill up all the capacity on the preferred cluster and its homogeneous peers before spilling to different core type. The current implementation defines capacity based on the number of CPUs in the cluster; so a cluster's shared resource is considered full if there are "n" runnable + running shared resource threads on the cluster with n cpus. This policy is different from the default scheduling policy of the edge scheduler since this always tries to fill up the native clusters to capacity even when non-native clusters might be idle.

##### Long Running Workload AMP Round Robining
The Edge scheduler implements a policy called "stir-the-pot" to round-robin long-running workload threads across clusters of various types, with the goal of ensuring those threads make roughly equal progress over time. This is essential for the performance of statically partitioned, multi-threaded workloads with NCPUs threads, as otherwise the threads on slower cores would become stragglers and the workload would lose out on a maximum amount of parallelism.
The scheduler implements stir-the-pot at the cadence of the quantum expiration and works by swapping a thread expiring its quantum with a thread on the opposite core type which has already expired quantum there. The swap itself occurs by having the slower core send its thread to the P-core involved in the swap, preempting the P-core thread which then spills down onto the newly available slow core based on the normal Edge migration policy. In order to reduce the chance of picking the same CPUs over and over unfairly for stir-the-pot, the swap selection scheme rotates the offset at which it begins the search for a candidate CPU of the opposite type, leading to a fair distribution on average.

# XNU kernel: Freezer

Details of how some processes can be swapped out to disk.

### Overview

The freezer is a limited form of swap on embedded. Under memory pressure, the freezer picks apps to freeze. For those apps, it compresses and swaps out all of their dirty memory. It then moves them to jetsam band 75 so that they're protected from jetsam.

### Freezing

The freezer thread is responsible for freezing processes. See `memorystatus_freeze_thread_should_run` in `bsd/kern/kern_memorystatus_policy.c` for details on specifically when the freezer thread runs. Generally speaking, we want the freezer to run when the device is under some memory pressure but before we start jetsamming things (so we can save apps from jetsam).

Every time the freezer thread wakes up it will try to freeze up to `memorystatus_pick_freeze_count_for_wakeup()` processes. This is generally 1 process except for app swap enabled devices (M1 and later iPads) which freeze more aggressively.

`memorystatus_freeze_top_process` is responsible for finding and freezing a candidate process. Only suspended apps are eligible. See app selection below for details on how a specific app is chosen. Note that applications may contain multiple processes. These processes should all be in the same coalition and will generally get frozen together. See coalitions below for details.

Once a process has been selected for freezing, we call `task_freeze` (`osfmk/kern/task.c`) which calls `vm_map_freeze` (`osfmk/vm/vm_map.c`). `vm_map_freeze` walks through the map twice. The first walk is an evaluation pass to determine if the map meets our criteria for freezing. This is basically just looking at the number of dirty shared vs. anonymous pages. See shared objects below for details. If the map meets our criteria, `vm_map_freeze` does a second pass to compress all of the dirty pages. The pages are all compressed into a new set of freezer segments hanging off the `freezer_ctx_chead`. If any already compressed pages are encountered (which is fairly typical), the compressed content is moved into these new freezer segments. The goal is to create a single virtually contiguous range of memory in the compressor for this app, so that we can write it out to storage. Note that these compressions and memcpys happen on the freezer thread and not one of the compressor threads.

Once we have finished creating this contiguous compressor VA range, we put those segments on the swapout queue and wake up the swapout thread. At this point we move the process to the freezer jetsam band (75). The swapout thread is responsible for issuing the I/Os to write those segments out to disk, so the freezer thread can move on to either block or freeze more processes.

#### Shared objects

The freezer has two limits on "shared memory". `memorystatus_frozen_shared_mb_max` is a global limit on the amount of shared memory that can be in the freezer. `memorystatus_freeze_shared_mb_per_process_max` is the maximum amount of shared memory that can be in a single process. `memorystatus_freeze_private_shared_pages_ratio` is the min ratio of private to shared pages that a process needs to be freezer eligible.

The definition of shared memory here is a bit funky. We look at the `refcnt` for the VM object and call it shared if it's greater than 1. We don't want to count memory that's simply mapped into the same process in multiple places though, so we do a quick forward scan in the map and subtract any other instances o f the object from the refcnt. This is not an exhaustive search of the map so it's possible to count an object as shared even if it's only mapped into a single process.

We assume that shared memory will be accessed by a non frozen process while the frozen process is suspended, and thus impose these limits. However, this is a flawed assumption. Shared memory is either:

1. shared with another process in the same coalition
1. shared with a daemon

For 1, all processes in the coalition should generally get suspended and frozen together. See coalitions below and Safari in particular for an exception.
For 2, daemons should not touch memory that is shared with a suspended app while that app is suspended.

So in theory we can get rid of these limits. However, when we tried to remove them we discovered they were masking an interesting bug: wired memory. IOSurface takes out multiple references on the backing VM objects. As a result this memory gets counted as shared and we don't freeze apps that have a lot of wired memory. Of course, apps should not hold onto wired memory when they're suspended. So when we find that a suspended process has a lot of wired memory we should avoid freezing it and report a memory exception (rdar://65856884). Then we can remove these shared memory heuristics: rdar://65954405.

#### App Selection

Currently, we freeze processes in the idle band in LRU order (apps that have been idle the longest get frozen first). This is very naive. In the past, we've tried predicting which apps will be used in the future and freezing those. However, these algorithms did not outperform LRU in a user A/B test, so they're not currently in use. See rdar://83112455 for details. I suspect this is do the app dock.

#### Coalitions

Many apps contain multiple processes which are grouped together in a coalition. Therefore, freezing an app may mean freezing more than 1 process. Every app coalition has a leader which is the main app process. We always freeze the leader process first (we skip coalition members that are not the leader). Once we freeze a coalition leader, we check for any xpc services in that coalition & freeze them one at a time. We do not freeze other types of coalition members.

Some XPC services opt out of freezing by setting `DisableFreezing` to true in the [RunningBoard](https://stashweb.sd.apple.com/projects/COREOS/repos/runningboard/browse)  dictionary section of their info plist.
RunningBoard implements this flag via the `MEMORYSTATUS_CMD_SET_PROCESS_IS_FREEZABLE` subcommand of `memorystatus_control`. This call sets the `P_MEMSTAT_FREEZE_DISABLED` bit on the `p_memstat_state` proc field. This is important for stateless XPC services like `MTLCompilerService`.

#### Safari

Safari is an interesting case for the freezer. It's also extremely important. Telemetry shows that Safari uses the majority of our freezer write budget daily. Interestingly, it also uses the plurality of swap writes on macOS (although depending on the release Chrome is sometimes above Safari on mac).

The MobileSafari process itself is fairly small. Each tab is a separate WebContent process in the Safari coalition. The WebContent processes are XPC services. [WebKit](https://codesearch.apple.com/result/WebKit-7614.1.20.1/%2Fpvc%2Fsources%2FWebKit-7614.1.20.1%2F_0%2FSource%2FWebKit%2FWebProcess%2Fcocoa%2FWebProcessCocoa.mm?query=MEMORYSTATUS_CMD_SET_PROCESS_IS_FREEZABLE&train=Sydney&resultsFilters=projects%3DWebKit&resultType=results#line-978) is responsible for telling us which tabs to freeze, and it does so through the same `MEMORYSTATUS_CMD_SET_PROCESS_IS_FREEZABLE` SPI as RunningBoard. We will freeze up to 10 coalition members (See `MAX_XPC_SERVICE_PIDS`), so that means up to 10 tabs.

#### Thaws

When a frozen process is resumed we call it a thaw. Functionally, this is identical to a regular app resume.  **We do not proactively load any of the dirty memory out of the swap file**. It's read back on demand via the page fault handler just like macOS / iPad swap.

Note that a thawed process, somewhat confusingly, is still considered frozen. This is because it may still have data on NAND. For example, consider a suspended & frozen app with 100MB of dirty memory on NAND. On resume it may only touch 20MB and thus the other 80MB stays on NAND. As a result, when the app is put back in the background it goes to band 75 instead of band 0. Aside from process termination the only way out of the freezer is demotion.

#### Refreeze

Once a thawed app goes back into the background, we may re-freeze it. The exact heuristics for re-freeze are determined by the freezer thread. See `memorystatus_freeze_pick_process` in `bsd/kern/kern_memorystatus_policy.c` for the implementation. In general, we try to freeze new processes before doing re-freezes. Once the freezer is full or we have no more candidate processes we will do a re-freeze.

Note that `vm_map_freeze` does **not** read data back in from NAND. It will copy compressed memory from existing in-memory segments to the new freezer segments, but it will skip over data that is already on NAND. See this check in `vm_compressor_relocate` (`osfmk/vm/vm_compressor.c`) for the implementation:

```c
if (C_SEG_IS_ON_DISK_OR_SOQ(c_seg_src) ||
    c_seg_src->c_state == C_IS_FILLING) {
```

### Demotion

Since thawing an app does not remove the frozen bit, processes generally remain in the freezer until they exit. But we have a limited number of slots in the freezer (and a swap file limit), so we don't have to keep processes around forever. Thus, once per day, we demote frozen process. Currently we demote up to 2 processes daily (4 on swap enabled iPads). See `memorystatus_demote_frozen_processes_using_thaw_count` in `bsd/kern/kern_memorystatus_freeze.c` for details on how a frozen process is picked.Only processes that have been thawed fewer than `kern.memorystatus_thaw_count_demotion_threshold` times are eligible.

When a process is demoted, it is **not** killed. It's simply put back into the idle band under the assumption that jetsam will kill it soon. Its dirty memory remains on NAND. It is no longer eligible for re-freeze at this point, but if it is resumed before it is killed it may be chosen again for the freezer.

### Budget

NAND writes are a limited resource. The drive can only sustain so many writes before it will start to fail. Therefore, the freezer has a daily write budget. This budget is determined by the storage team. Every 24 hours, the freezer starts a new interval (see `memorystatus_freeze_start_normal_throttle_interval` in `bsd/kern/kern_memorystatus_freeze.c`). This interval tracks the number of writes and ensures we stay under the budget. It also tracks daily telemetry which is reported back via [CoreAnalytics](https://coreanalytics.apple.com).

We get the budget from the storage layer via an IOCTL to the swap device. See `vm_swap_vol_get_budget` in `bsd/vm/vm_compressor_backing_file.c` for details. Note that we call this every day, but currently it does not change throughout the lifetime of the drive.

Unused budget **does** roll over between interval.

### Dock

On iOS, Duet maintains an [application dock](https://stashweb.sd.apple.com/projects/COREOS/repos/duet/browse/DuetActivitySchedulerDaemon/DuetActivitySchedulerDaemon/DASDock/_DASDock.m). This dock contains applications which the user is likely to keep using and they are placed in band 30 when idle. Importantly, docked apps are not eligible for the freezer since they're not in the idle band. This was done under the assumption that Duet would choose between putting apps in the freezer or the dock. But in practice these mechanisms have not been unified. This policy should be re-visited before determining if we can go back to using Duet's recommendations. In general, the best freezer candidates are likely in the app dock.

### Tunables

This table lists all of the freezer tunables. All tunables are set via [Trial](https://trial.apple.com). See `doc/trial.md` for information on xnu's trial integration.
On the trial website, the freezer namespace has two versions. "V1" is for iOS, and "V2" is for watchOS.
For local testing, all of these tunables can be set via sysctl(8)

| Name | Description |
| ---- | ----------- |
| kern.memorystatus\_freeze\_pages\_min | The min. number of resident pages that a process needs to be freezer eligible. |
| kern.memorystatus\_freeze\_processes\_max | The max. number of processes that can be frozen. Note that we can go a bit above this limit due to coalition freezing. |
| kern.memorystatus\_freeze\_jetsam\_band | The jetsam band for frozen processes |
| kern.memorystatus\_freeze\_private\_shared\_pages\_ratio | The min. ratio of private to shared pages needed for a process to be freezer eligible. |
| kern.memorystatus\_freeze\_min\_processes | The min. number of suspended processes needed to run the freeer |
| kern.memorystatus\_max\_freeze\_demotions\_daily | The maximum number of demotions that the freezer will do in one day |
| kern.memorystatus\_freeze\_budget\_multiplier | A percentage multiplier applied to the daily NAND budget. 0 -> no budget, 100 -> regular budget, 200 -> double budget, etc... |
| kern.memorystatus\_freezer\_use\_ordered\_list | Should we use the ordered app list? See app selection for details |
| kern.memorystatus\_freezer\_use\_demotion\_list | Should we use the ordered demotion list? |
| kern.memorystatus\_thaw\_count\_demotion\_threshold | The min. number of thaws needed for a frozen process to avoid demotion |
| kern.memorystatus\_freeze\_max\_candidate\_band | The maximum jetsam band that a freezer eligible process can be in |
| kern.memorystatus\_min\_thaw\_refreeze\_threshold | The min number of thawed procs that can trigger a re-freeze wakeup |

# XNU kernel: Memorystatus Subsystem

Dealing with memory pressure by forcibly recovering pages.

### Overview

The xnu memorystatus subsystem is responsible for recovering the system when we're running dangerously low
certain resources. Currently it monitors the following resources:

- memory
- vnodes
- compressor space
- swap space
- zone map VA

Depending on the resource, there are a variety of actions that memorystatus might take.
One of the most common actions is to kill 1 or more processes in an attempt to recover the system.
In addition to monitoring system level resources, the memorystatus code is also responsible
for killing processes that go over their per-process memory limits.

The memorystatus contains code to perform four actions in response to resource shortages:
- Kill Processes
- Freeze Processes
- Send warning notifications
- Swap memory from apps

Each of these actions are  covered in their own document in this folder.

### Code Layout

The memorystatus code lives on the BSD side of xnu. It's comprised of the following C files:

- `bsd/kern/kern_memorystatus_policy.c`
  Contains the policy decisions around when to perform which action.
- `bsd/kern/kern_memorystatus_freeze.c`
  Implementation of the freezer. See `doc/vm/freezer.md` for details.
- `bsd/kern/kern_memorystatus.c`
  Contains mechanical code to implement the kill and swap actions. Should not contain any policy
  (that should be in `bsd/kern/kern_memorystatus_policy.c`), but that's a recent refactor so
  is a bit of a WIP.
- `bsd/kern/kern_memorystatus_notify.c`
  Contains both the policy and mechanical bits to send out memory pressure notifications. See `doc/vm/memorystatus_notify.md`

And the following headers:
- `bsd/kern/kern_memorystatus_internal.h`
- `bsd/sys/kern_memorystatus_notify.h`
- `bsd/sys/kern_memorystatus_freeze.h`
- `bsd/sys/kern_memorystatus.h`

### Design

The memorystatus subsystem is designed around a central health check.
All of the fields in this health check are defined in the `memorystatus_system_health_t` struct. See `bsd/kern/kern_memorystatus_internal.h` for the struct definition.

Most of the monitoring and actions taken by the memorystatus subsystem happen in the `memorystatus_thread` (`bsd/kern/kern_memorystatus.c`). However, there are some synchronous actions that happen on other threads. See `doc/vm/memorystatus_kills.md` for more documentation on specific kill types.

Whenever it's woken up the memorystatus thread does the following:
1. Fill in the system health state by calling `memorystatus_health_check`)
1. Log this state to the os log (or serial if we're early in boot)
1. Check if the system is healthy via `memorystatus_is_system_healthy`
1. If the system is unhealthy, pick a recovery action and perform it. See `memorystatus_pick_action` (in `bsd/kern/kern_memorystatus_policy.c`) for the conditions that trigger specific actions. Note that we sometimes do pre-emptive actions on a healthy system if we're somewhat low on a specific resource. For example, we'll kill procs over their soft limit if we're under 15% available pages even if the system is otherwise healthy.
1. Go back to step 1 until the system is healthy and the thread can block.

Notice that the memorystatus thread does not explicitly check why it was woken up.
To keep the synchronization simple, anytime a resource shortage is detected the memorystatus
thread is woken up *blindly* and it will do a full system health check.

#### Jetsam Bands

The memorystatus subsystem has 210 priority levels. Every process in the system (except launchd) has a jetsam priority level. Higher numbers are more important.

Each priority level is tracked as a TAILQ linked list . There is one global array, `memstat_bucket`, containing all of these TAILQ lists.
A process's priority is tracked in the proc structure (See `bsd/sys/proc_internal.h`). `p_memstat_effective_priority` stores the proc's current jetsam priority, and `p_memstat_list` stores the TAILQ linkage. All lists are protected by the `proc_list_mlock` (Yes this is bad for scalability. Ideally we'd use finer grain locking or at least not share the global lock with the scheduler. See rdar://36390487) .

Many kill types kill in ascending jetsam priority level. See `doc/vm/memorystatus_kills.md` for more details.
The jetsam band is either asserted by [RunningBoard](https://stashweb.sd.apple.com/projects/COREOS/repos/runningboard/browse) (apps and runningboard managed daemons) or determined by the jetsam priority set in the [JetsamProperties](https://stashweb.sd.apple.com/projects/COREOS/repos/jetsamproperties/browse) database.

For reference, here are some of the band numbers:
| Band Number | Name | Description |
| ----------- | ---- | ----------- |
| 0 | `JETSAM_PRIORITY_IDLE` | Idle processes |
| 30 | `JETSAM_PRIORITY_BACKGROUND` | Docked apps on iOS. Some active daemons on other platforms. |
| 40 | `JETSAM_PRIORITY_MAIL` | Docked apps on watchOS. Some active daemons on other platforms. |
| 75 | `JETSAM_PRIORITY_FREEZER` | Suspended & frozen processes |
| 100 | `JETSAM_PRIORITY_FOREGROUND` | Foreground app processes |
| 140 | - | mediaserverd |
| 160 | `JETSAM_PRIORITY_HOME` | SpringBoard |
| 180 | `JETSAM_PRIORITY_IMPORTANT` | RunningBoard, watchdogd, thermalmonitord, etc.. |
| 190 | `JETSAM_PRIORITY_CRITICAL` | CommCenter |

See the full jetsam band reference on [confluence](https://confluence.sd.apple.com/display/allOSSystemsInternals/Jetsam#Jetsam-JetsamPriorities).

#### Daemon lifecycle

The memorystatus subsystem is heavily intertwined with daemon lifecycle. A full discussion of daemon lifecycle is outside the scope of this document. If you're curious, here are some good resources:
- [Daemon Overview](https://confluence.sd.apple.com/display/allOSSystemsInternals/Daemons#)
- [RunningBoard's Process Management Documentation](https://confluence.sd.apple.com/display/allOSSystemsInternals/Process+Management+Paradigms)
- [PressuredExit (A.K.A. activity tracking)](https://confluence.sd.apple.com/display/allOSSystemsInternals/Pressured+Exit)

From the perspective of memorystatus there are essentially two kinds of processes: managed and unmanaged. Managed processes have their lifecycle managed by RunningBoard and have the `P_MEMSTAT_MANAGED` bit set on the `p_memstat_state` field. RunningBoard moves these processes between different jetsam bands based on their open assertions.

Unmanaged processes go into their active jetsam band when they take out transactions.

Daemons have different memory limits when they're inactive (in band 0) vs. active (above band 0). The inactive memory limit, active memory limit, and active jetsam band are determined via [JetsamProperties](https://stashweb.sd.apple.com/projects/COREOS/repos/jetsamproperties/browse). [Launchd](https://stashweb.sd.apple.com/projects/COREOS/repos/libxpc/browse) reads the JetsamProperties database and passes these values down to the kernel via posix_spawn(2) attributes. memorystatus stashes these values on the proc structure (`p_memstat_memlimit_active`, `p_memstat_memlimit_inactive`, `p_memstat_requestedpriority`), and applies them as daemons move between states.

#### Memory Monitoring

Memorystatus makes most memory decisions based on the `memorystatus_available_pages` metric. This metric reflects the number of pages that memorystatus thinks could quickly be made free. This metric is defined in the `VM_CHECK_MEMORYSTATUS` macro in `osfmk/vm/vm_page.h`.

Currently on non-macOS systems, it's defined as `pageable_external + free + secluded_over_target + purgeable`. Breaking that down:
- `pageable_external`: file backed page count
- `free`: free page count
- `secluded_over_target`: `(vm_page_secluded_count - vm_page_secluded_target)`. This target comes from the device tree `kern.secluded_mem_mb`. Secluded memory is a special pool of memory that's intended for the camera so that it can startup faster on memory constrained systems.
- `purgeable`: The number of purgeable volatile pages in the system. Purgeable memory is an API for clients to specify that the VM can treat the contents of a range of pages as volatile and quickly free the backing pages under pressure. See `osfmk/mach/vm_purgable.h` for the API. Note that the API was accidentally exported with incorrect spelling ("purgable" instead of "purgeable")

Since we purge purgeable memory and trim the secluded pool quickly under memory pressure, this can generally be approximated to `free + file_backed` for a system under pressure.

The `VM_CHECK_MEMORYSTATUS` macro is called whenever a page is allocated, wired, freed, etc... Basically `memorystatus_available_pages` is supposed to always be accurate down to a page level. On our larger memory systems (8 and 16GB iPads in particular) this might be overkill.
And it calls into `memorystatus_pages_update` to actually update `memorystatus_available_pages` and issue the blind wakeup of the memorystatus thread if necessary. `memorystatus_pages_update` is also responsible for waking the freezer and memory pressure notification threads.

The following configurable (EDT) thresholds determine which actions to take when `memorystatus_available_pages` is low. Each action is taken until `memorystatus_available_pages` rises back above the threshold.

- `kern.memstat_pressure_mb`: only processes which have violated their "soft/HWM" memory limits may be killed (see `JETSAM_REASON_MEMORY_HIGHWATER`).\*
- `kern.memstat_idle_mb`: only processes whose priority is `JETSAM_PRIORITY_IDLE` may be killed (see `JETSAM_REASON_MEMORY_IDLE_EXIT`)
- `kern.memstat_critical_mb`: any process may be killed in ascending jetsam priority order (see `JETSAM_REASON_MEMORY_VMPAGESHORTAGE`)

\*Note that the memorystatus pressure threshold does *not* determine the "system memory pressure level" (used to send pressure notifications and trigger sustained-pressure jetsams), which is monitored via a different subsystem.

### Threads

This section lists the threads that comprise the memorystatus subsystem. More details on each thread are below.

| Thread name | Main function | wake event |
| ----------- | ------------- | ---------- |
| VM\_memorystatus\_1 | `memorystatus_thread` | `jt_wakeup_cond` in `jetsam_thread_state_t` |
| VM\_freezer | `memorystatus_freeze_thread` | `memorystatus_freeze_wakeup` |
| VM\_pressure | `vm_pressure_thread` | `vm_pressure_thread` |

#### VM\_memorystatus\_1

This is the jetsam thread. It's responsible for running the system health check and performing most jetsam kills (see `doc/vm/memorystatus_kills.md` for a kill breakdown).

It's woken up via a call to `memorystatus_thread_wake` whenever any subsystem determines we're running low on a monitored resource. The wakeup is blind and the thread will immediately do a health check to determine what's wrong with the system.

NB: There are technically three memorystatus threads: `VM_memorystatus_1`, `VM_memorystatus_2`, and `VM_memorystatus_3`. But we currently only use `VM_memorystatus_1`. At one point we tried to parallelize jetsam to speed it up, but this effort was unsuccessful. The other threads are just dead code at this point.

#### VM\_freezer

This is the freezer thread. It's responsible for freezing processes under memory pressure and demoting processes when the freezer is full. See `doc/vm/freezer.md` for more details on the freezer.

It's woken up by issuing a `thread_wakeup` call to the `memorystatus_freeze_wakeup` global. This is done in `memorystatus_pages_update` if `memorystatus_freeze_thread_should_run` returns true. It's also done whenever `memorystatus_on_inactivity` runs.

Upon wakeup the freezer thread will call `memorystatus_pick_freeze_count_for_wakeup` and attempt
to freeze up to that many processes before blocking. `memorystatus_pick_freeze_count_for_wakeup` returns 1 on most platforms. But if app swap is enabled (M1 and later iPad Pros) it will return the total number of procs in all eligible bands.

#### VM\_pressure

This is the memorystatus notification thread. It's woken up by the pageout thread via `vm_pressure_response`. `vm_pressure_response` is also called in `memorystatus_pages_update`.

When awoken it calls `consider_vm_pressure_events` which winds its way to `memorystatus_update_vm_pressure`. This routine checks if the pressure level has changed and issues memory pressure notifications. It also schedules the thread call for sustained pressure kills.

On macOS this thread also does idle exit kills.

### Snapshots

The memorystatus subsystem provides a snapshot mechanism so that
ReportCrash can generate JetsamEvent.ips files. These files contain
a snapshot of the system at the time that memorystatus performed
some kills. The snapshot data structure is `memorystatus_jetsam_snapshot_t` defined in `bsd/sys/kern_memorystatus.h`. Generally speaking the snapshot contains system level memory statistics along with entries for each process in the system. Since we do not want to wake up ReportCrash while the system is low on memory, we maintain one global snapshot (`memorystatus_jetsam_snapshot` in `bsd/kern/kern_memorystatus.c`) while we're performing kills and only wake up ReportCrash once the system is healthy again. See `memorystatus_post_snapshot` in `bsd/kern/kern_memorystatus.c` which is called right before the jetsam thread blocks.

**NB**: Posting the snapshot just means sending a notification to userspace that the snapshot is ready. Userspace (currently OSAnalytics) must make the `memorystatus_control` syscall with the `MEMORYSTATUS_CMD_GET_JETSAM_SNAPSHOT` subcommand to retrieve the snapshot. See `memorystatus_cmd_get_jetsam_snapshot` in `bsd/kern/kern_memorystatus.c` for details. Since we only have one global snapshot its cleared on read and thus can only have 1 consumer in userspace.

#### Freezer Snapshot
The freezer snapshot, `memorystatus_jetsam_snapshot_freezer`, is a second global jetsam snapshot object. It reuses the snapshot struct definition but only contains apps that have been jetsammed.
dasd reads this snapshot and uses it as an input for its freezer recommendation algorithm. However, we're not currently using the dasd recommendation algorithm for the freezer so this snapshot really only serves a diagnostic purpose today.
This snapshot is also reset when dasd reads it. Note that it has to be separate from the OSAnalytics snapshot so that these daemons can read the snapshots independently.

### Dumping Caches

In general system caches should be cleared before we do higher band jetsams. Userspace entities should do this via purgeable memory if possible, or memory pressure notifications if not. In the kernel, memorystatus calls `memorystatus_approaching_fg_band` when we're about to do a fg band kill. This in turn calls `memorystatus_dump_caches` to clear the PPLs cache and purge all task corpses. This also sends out a notification to other entities to clear their caches (see `memorystatus_issue_fg_band_notify`). To avoid unnecessary corpse forking and purging, memorystatus blocks all additional corpse creation after it purges them until the system returns to a healthy state.

# XNU kernel: Memorystatus Kills

The different types of memorystatus kills, when they're necessary, and how they're done.

### Kill Types

The following table lists all of the kill reasons, their corresponding `memorystatus_action_t`, the kill context (does the kill happen on the memorystatus thread, synchronously from another thread, etc...), and if the kill targets 1 pid or kills up the jetsam bands until the system is recovered.

More information on each kill type is provided below

| Reason                                             | memorystatus\_action\_t                                                  | context               | Marches up jetsam bands? |
| -------------------------------------------------- | ------------------------------------------------------------------------ | --------------------- | ------------------------ |
| `JETSAM_REASON_MEMORY_HIGHWATER`                   | `MEMORYSTATUS_KILL_HIWATER`                                              | `memorystatus_thread` | Yes                      |
| `JETSAM_REASON_VNODE`                              | N/A                                                                      | synchronously on thread that tries to allocate a vnode | Yes |
| `JETSAM_REASON_MEMORY_VMPAGESHORTAGE`              | `MEMORYSTATUS_KILL_TOP_PROCESS`                                          | `memorystatus_thread` | Yes                      |
| `JETSAM_REASON_MEMORY_PROCTHRASHING`               | `MEMORYSTATUS_KILL_AGGRESSIVE`                                           | `memorystatus_thread` | Yes                      |
| `JETSAM_REASON_MEMORY_FCTHRASHING`                 | `MEMORYSTATUS_KILL_TOP_PROCESS`                                          | `memorystatus_thread` | No                       |
| `JETSAM_REASON_MEMORY_PERPROCESSLIMIT`             | N/A                                                                      | thread that went over the process' memory limit | No |
| `JETSAM_REASON_MEMORY_DISK_SPACE_SHORTAGE`         | N/A                                                                      | thread that disabled the freezer | Yes |
| `JETSAM_REASON_MEMORY_IDLE_EXIT`                   | `MEMORYSTATUS_KILL_IDLE`                                                 | `vm_pressure_thread`  | No                       |
| `JETSAM_REASON_ZONE_MAP_EXHAUSTION`                | `MEMORYSTATUS_KILL_TOP_PROCESS`                                          | `memorystatus_thread` or thread in a zalloc | No |
| `JETSAM_REASON_MEMORY_VMCOMPRESSOR_THRASHING`      | `MEMORYSTATUS_KILL_TOP_PROCESS`                                          | `memorystatus_thread` | No                       |
| `JETSAM_REASON_MEMORY_VMCOMPRESSOR_SPACE_SHORTAGE` | `MEMORYSTATUS_KILL_TOP_PROCESS` / `MEMORYSTATUS_NO_PAGING_SPACE`         | `memorystatus_thread` | No |
| `JETSAM_REASON_LOWSWAP`                            | `MEMORYSTATUS_KILL_SUSPENDED_SWAPPABLE` or `MEMORYSTATUS_KILL_SWAPPABLE` | `memorystatus_thread` | Yes                      |
| `JETSAM_REASON_MEMORY_VMPAGEOUT_STARVATION`        | `MEMORYSTATUS_KILL_TOP_PROCESS`                                          | `memorystatus_thread` | Yes                      |
| `JETSAM_REASON_MEMORY_SUSTAINED_PRESSURE`          | N/A                                                                      | `vm_pressure_thread`  | No                       |
| `JETSAM_REASON_MEMORY_CONCLAVELIMIT`               | N/A                                                                      | thread that went over the process' memory limit | No |

#### JETSAM\_REASON\_MEMORY\_HIGHWATER

These are soft limit kills. When the number of available pages is below `memorystatus_available_pages_pressure`, the `memorystatus_thread` will perform these kills. Any process over its soft memory limit is eligible. Processes are killed in ascending jetsam priority order.

#### JETSAM\_REASON\_VNODE

When the system hits the vnode limit, and the VFS subsystem is not able to recycle any vnodes, we kill processes in ascending jetsam priority order to free up vnodes. These kills happen synchronously on the thread that is trying to acquire a vnode.

#### JETSAM\_REASON\_MEMORY\_VMPAGESHORTAGE

The number of available pages is below `memorystatus_available_pages_critical`. The `memorystatus_thread` will kill processes in ascending priority order until available pages is above `memorystatus_available_pages_critical`.

#### JETSAM\_REASON\_MEMORY\_PROCTHRASHING

This is also known as aggressive jetsam. If we determine that the idle band contains exclusively false idle daemons, and there are at least 5 daemons in the idle band, we will trigger proc thrashing jetsams. These can kill up to and above the foreground band in an attempt to relieve the false idle problem.

False idle daemons are daemons in the idle band that relaunch very quickly after they're killed. This generally indicates a programming error in the daemon (they're doing work without holding a transaction). Because the daemons re-launch very quickly we can get stuck in jetsam loops where the daemons are re-launching while we're killing other false idle daemons and this monopolizes two cores. Proc thrashing jetsams are a last ditch attempt to fix this by hopefully killing whatever higher band process is talking with the idle daemon.

False idleness is determined based on the relaunch likelihood provided by launchd. launchd tracks the duration between jetsam kill and relaunch for daemons. It passes the last 10 durations to posix_spawn(2) via `posix_spawnattr_set_jetsam_ttr_np`. This function sorts the durations into the following buckets:

1. 0 - 5 seconds
1. 5 - 10 seconds
1. \> 10 seconds

If the majority of durations are in bucket 1 the daemon is marked with `POSIX_SPAWN_JETSAM_RELAUNCH_BEHAVIOR_HIGH`, if the majority of durations are in bucket 2 the daemon is marked with `POSIX_SPAWN_JETSAM_RELAUNCH_BEHAVIOR_MEDIUM`, and if the majority of durations are in bucket the daemon is marked with `POSIX_SPAWN_JETSAM_RELAUNCH_BEHAVIOR_LOW`. Daemons with `POSIX_SPAWN_JETSAM_RELAUNCH_BEHAVIOR_HIGH` are considered false idle by the aggressive jetsam algorithm.

The relaunch likelihood also impacts the amount of time that the daemon gets in the aging band. This is currently band 10 for daemons. Daemons with high relaunch likelihood get 10 seconds in the aging band, medium relaunch likelihood grants 5 seconds, and low relaunch likelihood daemons only get 2 seconds. See `memorystatus_sysprocs_idle_time` in `bsd/kern/kern_memorystatus.c`.

#### JETSAM\_REASON\_MEMORY\_FCTHRASHING

The system is causing too much pressure file backed memory. Specifically the phantom cache has detected pressure (based on the rate that we're paging out and reading back in the same data) or the number of old segments (older than 48 hours) in the compressor pool is above our limit and the compressor isn't out of space or thrashing.

In this case the `memorystatus_thread` kills the process with the lowest jetsam priority and resets the phantom cache samples.

#### JETSAM\_REASON\_MEMORY\_PERPROCESSLIMIT

The process has gone over its hard limit. The process is immediately killed. This kill happens on the thread that tried to allocate a new page. Specifically every page insertion into a process's pmap increases the `phys_footprint` of the process in its ledger. Memorystatus sets a limit on the `phys_footprint` ledger field based on the value from [JetsamProperties](https://stashweb.sd.apple.com/projects/coreos/repos/jetsamproperties/browse), which was passed in via launchd, and registers a callback when the limit is exceeded.

Note that memorystatus also registers the `phys_footprint` limit when it's a soft limit. In that case the callback does a simulated crash instead of a per process limit kill. This provides crash reports for daemons that go over their soft limit on systems where there's not enough pressure to cause highwatermark kills.

#### JETSAM\_REASON\_MEMORY\_DISK\_SPACE\_SHORTAGE

This only happens on platforms with `CONFIG_FREEZE`. Currently this is just iOS. When the system is very low on storage, [CacheDelete](https://stashweb.sd.apple.com/projects/COREOS/repos/cachedelete/browse]), via [CacheDeleteServices](https://stashweb.sd.apple.com/projects/COREOS/repos/cachedeleteservices/browse), sets the `vm.freeze_enabled` sysctl. The thread that performs this sysctl then kills every frozen process so that we can fully reclaim all of the swap files.
Since frozen processes can be in any band <= foreground, we scan the bands for procs with the `P_MEMSTAT_FROZEN` bit set.

See `kill_all_frozen_processes` in `bsd/kern/kern_memorystatus_freeze.c` for the implementation.

#### JETSAM\_REASON\_MEMORY\_IDLE\_EXIT

The process was terminated while idle (i.e. clean or assertion-less). On iOS, this occurs whenever the available page count falls below `kern.memorysattus.available_pages_idle`.

On macOS, when the memory pressure level escalates above normal, the memorystatus notification thread calls `memstat_kill_idle_process()` to kill 1 idle daemon per second, up to a maximum of 100 daemons per normal \-\> pressure transition. These daemons must be opted in to idle-exit and clean. Note that apps may also appear in the idle band when they are app-napped, but are not eligible to be killed via this mechanism.

#### JETSAM\_REASON\_ZONE\_MAP\_EXHAUSTION

Zalloc has run out of VA. If the zone allocator is able to find a good candidate process to kill, it performs a synchronous kill. If not, it asks the `memorystatus_thread` to pick and kill a process. Memorystatus will kill the process with the lowest jetsam priority.

#### JETSAM\_REASON\_MEMORY\_VMCOMPRESSOR\_THRASHING

The compressor has detected that we've exceeded a specific number of compressions and decompressions in the last 10 m.s. The `memorystatus_thread` will kill the process with the lowest jetsam priority and reset the compressor thrashing statistics.

NB: These thresholds are very old and have probably not scaled well with current hardware. According to telemetry these kills are very rare.

#### JETSAM\_REASON\_MEMORY\_VMCOMPRESSOR\_SPACE\_SHORTAGE

The compressor is at or near either the segment or compressed pages limit.

On iOS, the `memorystatus_thread` will kill in ascending jetsam priority order until the space shortage is relieved. If the compressor hits one of these limits while swapping in a segment, it will perform these kills synchronously on the thread doing the swapin. This can happen on app swap or freezer enabled systems.

On macOS, the `memorystatus_thread` will instead perform a "no-paging-space" action, which entails either killing the largest process if it has over half of the compressed pages on the system, or invoking a process's voluntary `pcontrol` action (one of: kill, suspend, or throttle). The no-paging-space action is only performed on one process every 5 seconds. If all `pcontrol`'s have been completed and the system is still out of paging space, a notification is sent to put up the "Out of Application Memory" dialuge, asking the user to Force Quit an application.

#### JETSAM\_REASON\_LOWSWAP

We're on an app swap enabled system (currently M1 or later iPads) and we're unable to allocate more swap files (either because we've run out of disk space or we've hit the static swapfile limit).
Memorystatus will kill swap eligible processes (ones in app coalitions) in ascending jetsam priority order. If we're approaching but not yet at the swapfile limit we will limit the kills to suspended apps.

#### JETSAM\_REASON\_MEMORY\_SUSTAINED\_PRESSURE

System has been at the kVMPressureWarning level for >= 10 minutes without escalating to critical.
The memorystatus notification thread schedules a thread call to perform these kills. We will only kill idle processes and will pause for 500 m.s. between each kill. If we kill the entire idle band twice and the pressure is not relieved we give up because the pressure is coming from above the idle band.

Many system services (especially dasd) check the pressure level before doing work, so it's not good for the system to be at the warning level indefinitely.

#### JETSAM\_REASON\_MEMORY\_CONCLAVELIMIT

This behaves similarly to `JETSAM_REASON_MEMORY_PERPROCESSLIMIT`, except that it occurs when the process's corresponding conclave crosses its memory limit. The exclave memory use is reported in the `conclave_mem` ledger, and is not added to the process footprint. This is not currently implemented.

### Picking an action

`memorystatus_pick_action` in `bsd/kern/kern_memorystatus_policy.c` is responsible for picking an action that the memorystatus thread will perform to recover the system. It does this based on the system health.

The logic is roughly as follows:

If the system is unhealthy, see `memorystatus_is_system_healthy` in `bsd/kern/kern_memorystatus_policy.c`, or the number of available pages is below `memorystatus_available_pages_pressure`, perform high watermark kills.
Once we have no more high watermark kills, check if we should do aggressive jetsam. If not, we do `MEMORYSTATUS_KILL_TOP_PROCESS` and pick the specific kill cause based on the reason that the system is unhealthy.

App swap enabled systems add in `MEMORYSTATUS_KILL_SWAPPABLE` and `MEMORYSTATUS_KILL_SWAPPABLE_SUSPENDED` actions. These happen when the system is under pressure or unhealthy and we see that we're low on swap. We will only kill running swappable processes if we're out of swap space.

# XNU kernel: Memorystatus Notifications

This document details the notifications published by the memorystatus subsystem to userspace.

### Dispatch Sources

Handlers can be registered for pressure and limit notifications via the
creation of a dispatch source of type `DISPATCH_SOURCE_TYPE_MEMORYPRESSURE`.
See `dispatch_source_create(3)`.

UIKit further exposes handlers for App
developers. See
[Responding to Low Memory Warnings](https://developer.apple.com/documentation/xcode/responding-to-low-memory-warnings).

### Memory Limits

Processes may subscribe to notifications regarding memory limits.

| Type     | Knote Flags                             | Dispatch Source Mask                          | Description                                                                         |
| -------- | --------------------------------------- | --------------------------------------------- | ----------------------------------------------------------------------------------- |
| WARN     | `NOTE_MEMORYSTATUS_PROC_LIMIT_WARN`     | `DISPATCH_MEMORYPRESSURE_PROC_LIMIT_WARN`     | Process has reached 80% of its memory limit.                                        |
| CRITICAL | `NOTE_MEMORYSTATUS_PROC_LIMIT_CRITICAL` | `DISPATCH_MEMORYPRESSURE_PROC_LIMIT_CRITICAL` | Process has violated memory limit. Only sent if the memory limit is non-fatal/soft. |

### Memory Pressure

The kernel tracks its current "pressure level" via
`memorystatus_vm_pressure_level`. There are 5 distinct levels of pressure:

| Level      | Value | Knote Flags                           | Dispatch Source Mask               | Description                                                                              |
| ---------- | ----- | ------------------------------------- | ---------------------------------- | ---------------------------------------------------------------------------------------- |
| `Normal`   | 0     | `NOTE_MEMORYSTATUS_PRESSURE_NORMAL`   | `DISPATCH_MEMORYPRESSURE_NORMAL`   | Device is operating normally. No action is required.                                     |
| `Warning`  | 1     | `NOTE_MEMORYSTATUS_PRESSURE_WARN`     | `DISPATCH_MEMORYPRESSURE_WARN`     | Device is beginning to experience memory pressure. Consider relaxing caching policy.     |
| `Urgent`   | 2     | N/A                                   | N/A                                | Synonymous with `Warning`.                                                               |
| `Critical` | 3     | `NOTE_MEMORYSTATUS_PRESSURE_CRITICAL` | `DISPATCH_MEMORYPRESSURE_CRITICAL` | Device is in a critical memory state. Expect latencies and consider dropping all caches. |
| `Jetsam`\* | 4     | `NOTE_MEMORYSTATUS_JETSAM_FG_BAND`    | `N/A`                              | Jetsam is approaching the FOREGROUND band.                                               |

\*`Jetsam` is only subscribable by kernel threads.

#### Available Memory

The VM monitors the amount of "available memory" , which comprises the following:

```
AVAILABLE_NON_COMPRESSED_MEMORY = (active + inactive + free + speculative)
AVAILABLE_MEMORY = (AVAILABLE_NON_COMPRESSED_MEMORY + compressed)
```

In other words, `AVAILABLE_NON_COMPRESSED_MEMORY` tracks all of the memory on
the system that is either free or reclaimable (everything that is not either
wired, compressed, or stolen). `AVAILABLE_MEMORY` tracks all memory that
is reclaimable, free, or being used to store compressed anonymous memory (i.e.
not wired or stolen). Compressed anonymous memory may be further "reclaimed"
via swapping or compaction, and thus is considered "available".

#### Pressure Thresholds

Pressure states are triggered when `AVAILABLE_NON_COMPRESSED_MEMORY` dips
below the following thresholds:

| Level       | Rising Threshold                                     | Falling Threshold                                    |
| ----------- | ---------------------------------------------------- | ---------------------------------------------------- |
| `Warning`   | `VM_PAGE_COMPRESSOR_COMPACT_THRESHOLD`               | `1.2 * VM_PAGE_COMPRESSOR_COMPACT_THRESHOLD`         |
| `Critical`  | `1.2 * VM_PAGE_COMPRESSOR_SWAP_UNTHROTTLE_THRESHOLD` | `1.4 * VM_PAGE_COMPRESSOR_SWAP_UNTHROTTLE_THRESHOLD` |

These thresholds are described by:

| Threshold                                      | Embedded Value            | macOS Value               | Description                                               |
| ---------------------------------------------- | ------------------------- | ------------------------- | --------------------------------------------------------- |
| `VM_PAGE_COMPRESSOR_COMPACT_THRESHOLD`         | `0.5 * AVAILABLE_MEMORY`  | `0.5 * AVAILABLE_MEMORY`  | Initiate minor-compaction of compressed segments.         |
| `VM_PAGE_COMPRESSOR_SWAP_THRESHOLD`            | `0.3 * AVAILABLE_MEMORY`  | `0.4 * AVAILABLE_MEMORY`  | Begin major-compaction & swapping of compressed segments. |
| `VM_PAGE_COMPRESSOR_SWAP_UNTHROTTLE_THRESHOLD` | `0.25 * AVAILABLE_MEMORY` | `0.29 * AVAILABLE_MEMORY` | Un-throttle the swapper thread.                           |

#### Kernel Monitoring

Kernel/kext threads may monitor the system pressure level via
`mach_vm_pressure_level_monitor()` which allows the current pressure level to
be queried or the calling thread to block until the pressure level changes.

#### Differences from Jetsam

The jetsam control loop monitors a different measure of "available" memory
(`memorystatus_available_pages`, see memorystatus.md).
This available page count is the subset of `AVAILABLE_NON_COMPRESSED_MEMORY`
that is fully-reclaimable -- (file-backed + free + secluded-over-target +
purgeable). Jetsam monitors the ratio of these fully-reclaimable pages to
_all_ pages (max_mem), rather than only "available" pages as monitored for
pressure.

The design goals of jetsam and vm_pressure can be thought of in the following
way.

Jetsam attempts to maintain a sufficiently large pool of
fully-reclaimable memory to satisfy transient spikes in page demand. This pool
need not be overly large; thus jetsam thresholds are generally on the order of
5%/10%/15% of max_mem.

Conversely, vm_pressure attempts to maintain the amount of memory available to
the working set of processes. On a healthy system, this should be at least a
majority of the memory not otherwise wired down or stolen by the operating
system. If overall memory demand is such that, even with compression, the
working set no longer fits in available memory, then the system begins making
room by notifying processes, dropping caches, defragmenting the compressor pool,
and swapping to disk.

### Low Swap Notifications (macOS only)

When the compressor has exhausted its available space (VA or compressed-pages
limit), it will notify registered process via `NOTE_MEMORYSTATUS_LOW_SWAP` /
`DISPATCH_MEMORYPRESSURE_LOW_SWAP`. This notification is restricted to the
root user.

### MallocStackLogging

MallocStackLogging (MSL) can enabled/disabled via the same memorystatus knote.
The mask is `NOTE_MEMORYSTATUS_MSL_STATUS`/`DISPATCH_MEMORYPRESSURE_MSL_STATUS`.
libdispatch registers a source with this type for all processes with a handler
that calls into libmalloc to enable/disable MSL.

# XNU kernel: Pageout Scan

The design of Mach VM's paging algorithm (implemented in `vm_pageout_scan()`).

### Start/Stop Conditions

When a thread needs a free page it calls `vm_page_grab_options`. If the
system is running low on free pages for use (i.e.
`vm_page_free_count < vm_page_free_reserved`), the faulting thread will block in
`vm_page_wait()`. A subset of privileged (`TH_OPT_VMPRIV`) VM threads may
continue continue grabbing "reserved" pages without blocking.

Whenever a page is grabbed and the free page count is nearing its floor
(`vm_page_free_count < vm_page_free_min`), a wakeup is immediately issued to
the pageout thread (`VM_pageout_scan`) is woken. `VM_pageout_scan` is
responsible for freeing clean pages and choosing dirty pages to evict so that
incoming page demand can be satisfied.

The pageout thread will continue scanning for pages to evict until all of the
following conditions are met:
1. The free page count has reached its target (`vm_page_free_count >=
vm_page_free_target`)\*
2. there are no privileged threads waiting for pages (indicated by
`vm_page_free_wanted_privileged`)
3. there are no unprivileged threads waiting for pages (indicated by
`vm_page_free_wanted`)

\*Invariant: `vm_page_free_target > vm_page_free_min > vm_page_free_reserved`

### A Note on Complexity
The state machine is complex and can be difficult to predict. This document
serves as a high-level overview of the algorithm. Even seemingly minor
changes to tuning can result in drastic behavioral differences when
the system is pushed to the extreme.

### Contribution Guidelines (Internal)

1. The `return_from_scan` label is the only spot where `vm_pageout_scan()`
will stop. A single exit path makes for readability and understandability. Try
to keep it that way.
2. Try to reduce the use of backwards `goto`s. Great care has been taken to
remove these patterns. Don't regress readability! A to-be-completed
[refactor](https://stashweb.sd.apple.com/projects/COREOS/repos/xnu/pull-requests/21219/overview)
removes the remaining backwards `goto`s.
3. Be wary of 2nd order effects. For example:
  - How might a bias towards paging anonymous memory affect jetsam? Too many
  file backed pages may preclude jetsam from running and leave the system
  unresponsive because of constant pageout/compressor activity
  - How will varying compression ratios change the effectiveness of the
  pageout algorithm? A bias towards anonymous pages may result in quicker
  exhaustion of the compressor pool and increased memory pressure from the
  resident compressed pages.

It is critical that the pageout thread not block except as dictated by its
state machine (e.g. to yield VM locks, to wait until the free page pool is
depleted). Be very wary of introducing any new synchronization dependencies
outside of the VM.

### The Pageout Algorithm
This section documents xnu's page eviction algorithm (`VM_pageout_scan`). It is broken into 5 "phases."

#### Phase 1 - Initialization & Rapid Reclamation
* Initialize the relevant page targets that will guide the algorithm
(`vps_init_page_targets()`). This determines how much anonymous memory and
speculative memory to keep around. Look at the refactor #2 for a more cohesive
collection of all the target page threshold calculations.
* Initialize the Flow Control machine to its default state (`FCS_IDLE`).
* Reclaim "cheap" memory from any other subsystems. These must be fast and non-blocking.
  - `pmap_release_pages_fast()`

**Note**: Phase 2 - 5 comprise the "FOR" loop in PageoutScan. The PageQ lock
(`vm_page_queue_lock`) is held for most of this loop.

#### Phase 2
Check to see if we need to drop the PageQ lock:
- We have been holding for quite some time. The compressor/compactor
  may need it.
- Drop the lock, free any pages we might have accumulated (usually
  after a few iterations through the loop)
- Wake up the compactor and try to retake the lock. If the compactor
  needed it, it would have grabbed it and we might block.
- We need a vm-object lock but another thread is holding it. That thread
  may also need the PageQ lock.
- Drop the PageQ lock for 10us and try again.
- Another thread (usually the NVMe driver) is waiting for the PageQ lock so
  it can free some pages back to the VM. Yield the PageQ lock and see if that
  helps.

General Page Q management:
1. Check for overflow secluded pages (secluded count > secluded target) to push
   to the active queue.
2. Deactivate a single page. This deactivated page should "balance" the reactivated
   or reclaimed page that we remove from one of the inactive/anonymous queues below.
3. Are we done? (`return_from_scan`)?
4. Check for:
  - "ripe" purgeable vm-object.
  - a speculative queue to age
  - a vm-object in the object cache to evict
5. If we found any actions to take in step 4, repeat Phase 2. Else, continue
   to Phase 3.

#### Phase 3
The following page queues are eligible to be reclaimed from:
- Inactive Queue: deactivated file-backed pages
- Speculative Queue: file-backed pages which have never been activated. These
  are generally generated by read-ahead.
- Anonymous Queue: deactivated anonymous pages
- Cleaned Queue: File backed pages that have been "cleaned" by writing their
  contents back to disk and are now reclaimable. This queue is no longer used.

1. Update the file cache targets. (TODO: how?)
2. Check the Flow Control state machine to evaluate if we should block to
   allow the rest of the system to make forward progress.
   - If the queues of interest are all empty, block for 50ms. There is nothing
     `pageout_scan` can do, but the other VM threads may be able to make progress.
   - If we have evaluated a significant number of pages without making *any*
     progress (reactivations or frees), block for 1ms.
   - If the compressor queues are full ("throttled"):
     - `FCS_IDLE`: There are plenty of file-backed pages, bias the loop towards reclaiming these
     - `FCS_DELAYED`: If the deadlock-detection period has elapsed then wakeup
       the garbage collector, increase the reclamation target by 100, and
       change state to `FCS_DEADLOCK_DETECTED`. Else, block.
    - `FCS_DEADLOCK_DETECTED`: If the reclamation target is met, change state
      back to `FCS_DELAYED`. Else, restart from Phase 2.

#### Phase 4
We must now choose a "victim" page to attempt to reclaim. If a candidate page
has been referenced since deactivation, it will be reactivated (barring
certain "force-reclaim" conditions).

1. Look for clean or speculative pages (unless we specifically want an
   anonymous one).
2. On non-app-swap systems (macOS), look for a "self-donated" page.
3. Look for a background page. On Intel systems, we heavily bias towards
   background pages during dark-wake mode to ensure background tasks (e.g.
   Software Update) do not disrupt the user's normal working set.
4. Look for 2 anonymous pages for every 1 file-backed page.\* This ratio comes
   from the days of spinning disks and software compression, where re-faulting a
   file-backed page was roughly twice as costly as an anonymous one.
5. If steps 1-4 could not find an unreferenced page, restart from Phase 2.

\* Certain extreme conditions may cause the 2:1 ratio to be ignored:
  - The file-cache has fallen below its minimum size -> choose anonymous
  - The number of inactive file-backed pages is less than 50% of all
    file-backed pages -> choose anonymous
  - The free page count is dangerously low (compression may require free pages
    to compress into) -> choose file-backed

#### Phase 5
We have found a victim page, and will now attempt to reclaim it. "Freed" pages
are placed on a thread-local free queue to be freed to the global free queue
in batches during Phase 2.

1. Pull the page off of its current queue.
2. *Try* to take the vm-object lock corresponding to the victim page. Note
   that this is an inversion of the typical lock ordering (vm-object ->
   page-queues). As such, `pageout_scan` cannot block if the lock is currently
   held by another thread. If it cannot take the vm-object lock, then identify
   another potential victim page via Phase 4 and tell the system that a
   "privileged" thread wants its vm-object lock (precluding other threads
   from taking the lock until the privileged thread has had an opportunity
   to take it), drop the PageQ lock, pause for 10µs, and restart from Phase 2.
3. Evaluate the page's current state:
  - `busy`: this page is being transiently operated on by another thread,
    place it back on its queue and restart from Phase 2.
  - `free_when_done`/`cleaning`: this page is about to be freed by another
    thread. Skip it and restart from Phase 2.
  - `error`/`absent`/`pager==NULL`/`object==NULL`: this page can be freed
    without any cleaning. Free the page.
  - `purgeable(empty)`: object has already been purged, free the page.
  - `purgeable(volatile)`: We'll purge this object wholesale once it is ripe,
    so compressing it now isn't worth the work. Skip this page and restart
    from Phase 2.
4. Check (with the pmap) if the page has been modified or referenced.
5. If the page has been referenced since we identified it as a victim, consider
   reactivating it. If we have consecutively re-activated a sufficient number
   of pages, then reclaim the page anyway to ensure forward progress is made.\*
   On embedded systems, a sufficient number of these forced reclamations will
   trigger jetsams. Pages which were first faulted by real-time threads are
   exempted from these forced reclamations to prevent audio glitches.
6. Disconnect the page from all page-table and virtual mappings. If it is
   anonymous, leave a breadcrumb in the page table entry for memory accounting
   purposes.
7. If the page is clean, free it.
8. Otherwise, the page is dirty and needs to be "cleaned" before it can be reclaimed.
   Place it on the relevant pageout queue (i.e. compressor for anonymous and external
   for file-backed) and wakeup the relevant VM thread.
9. Restart from Phase 2.

\* This can happen when the working set turns over rapidly or the system is
seriously overcommited. In such cases, we can't rely on the LRU approximation
to identified "good" victims and need to reclaim whatever we can find.

### Historical Experiments

#### Latency-based Jetsam
By placing a "fake" page in the active page queue with an associated timestamp,
we can track the rate of paging by measuring how long it takes for the page to
be identified as a victim by `pageout_scan`. A rapid paging rate indicates
that the system cannot keep up with memory demand via paging alone. In such
cases, jetsams would be invoked directly by `pageout_scan` to free larger
amounts of memory and reduce demand.

Experiments with this implementation highlighted that many iterations of
`pageout_scan` are required before the latency-detection mechanism will
trigger. The delay imposed by these LPF-characteristics was often larger than
the existing page-shortage mechanism and regressed use cases like Camera launch.
Further, performing kills directly on the pageout thread added significant
latency.

Re-introducing the paging-rate measurement without the jetsam-trigger may be
worthwhile for diagnosing system health.

#### Dynamic Scheduling Priority
In theory, a misbehaving low-priority thread can generate lots of page demand,
invoking `pageout_scan` to run at a very high priority (91). Thus, the low-priority
thread can effectively preempt higher-priority user threads and starve them of
the core(s) used by the VM thread(s). This can be mitigated by using
propagating the priority of threads waiting on free pages to `pageout_scan`,
allowing `pageout_scan` to only run at a priority as high as its highest waiter.

This approach was enabled on low core-count devices (i.e. watches) for 1-2
years. However, it eventually appeared to contribute to audio glitches and had
to be disabled.

In general, *any* page-wait (even short ones) can be catastrophic for latency
sensitive/real-time threads, especially if those threads will also have to
wait for an I/O to complete after the page-wait. By slowing the preemptive
paging done without any waiters (at `pageout_scan`'s now low base priority),
the likelihood of page-waits increases.

# XNU kernel: VM API parameter sanitization

Validating parameter values passed to virtual memory APIs primarily from user
space.

### Overview

VM parameter sanitization aims to eliminate shallow input validation
bugs like overflows caused by rounding addresses to required page size,
by providing a set of APIs that can be used to perform consistent, thorough
mathematical checks on the input. This allows for the rest of the subsystem to
freely operate on the input without worrying that future computations may
overflow. Note that these APIs are meant to primarily catch issues with
mathematical computation and are not responsible for checking if the input
value is within certain expected bounds or valid in the context of a specific
VM API.

### Semantic types

To enforce that sanitization is performed on input prior to use,
unsafe input types are encapsulated as opaque types (i.e wrapped inside a
transparent union) to the internal implementation of the VM APIs. Performing
mathematical operations on these opaque values without calling the
respective sanitization functions (that validates and unwraps them)
will generate a compiler error.

Types that are typically considered unsafe (i.e require sanitization) include:
- Address/offset for example vm_offset_t and vm_address_t
- Size for example vm_size_t
- Various flags like vm_prot_t and vm_inherit_t

### Sanitizer functions

The functions that sanitize various types of input values are implemented
in `vm_sanitize.c` and documented in their corresponding header
`vm_sanitize_internal.h`.

### VM API boundary

VM functions can be called from three places: userspace, kexts, and xnu itself.
Functions callable from userspace should be fully sanitized. Functions
callable from kexts and xnu are less thoroughly covered today.

### Telemetry and error code compatibility

When VM parameter sanitization finds a problem, it does the following:
- returns an error to the API's caller
- optionally *rewrites* that error first, either to a different
  error code or to `KERN_SUCCESS`.
- optionally *telemeters* that error, sending it to CoreAnalytics and ktriage.

The option to rewrite and/or telemeter is chosen based on the sanitizer
type and on the identity of the VM API that called the sanitizer.
The VM API identity is the `vm_sanitize_caller_t` passed to the sanitizer
function. This identity contains function pointers that override the
default behavior (i.e. no rewrite, no telemetry). The overrides, if any, are set
by `VM_SANITIZE_DEFINE_CALLER` in `vm_sanitize_error_compat.c`.

Error code rewrites change the error code to better match historical
behavior for binary compatibility purposes. There are two possible rewrites:
1. rewrite an error code to be a different error code.
2. rewrite an error code to be `KERN_SUCCESS`. The VM API returns success
   immediately without executing the rest of its implementation.
Not all changed error codes are (or could be) rewritten.

Telemetry similarly may record two cases:
1. The error code being returned differs from its historical value.
2. The error code being returned would be different from its historical
   value, but a rewrite has changed it to match the historical value instead.
Not all changed error codes are (or could be) telemetered. Currently all
rewrites performed are telemetered.

An outline of the sequence:
1. VM API calls a sanitizer function, passing its own identity in `vms_caller`.
2. `vm_sanitize_<kind>` looks for invalid parameters.
3. If an invalid parameter is found, the sanitizer calls
   `vm_sanitize_err_compat_<kind>` to handle any rewrites or telemetry.
4. `vm_sanitize_err_compat_<kind>` looks for an override handler
   for that type in the caller's identity, and calls it if present.
5. `vm_sanitize_err_compat_<kind>_<caller>`, the override handler, examines the
   parameters and chooses whether to rewrite and/or telemeter this error.
   It returns a `vm_sanitize_compat_rewrite_t` containing its decision.
6. `vm_sanitize_err_compat_<kind>` applies any requested error code rewrite
   and sends any requested telemetry.
7. The VM API receives the error from the sanitizer and returns it.

There is a complication in step #7: how do the error compat and
the sanitizer tell the VM API that it should halt and return `KERN_SUCCESS`
immediately, distinct from the sanitizer telling the VM API that
sanitization succeeded and the VM API should proceed normally?
The scheme looks like this:
- sanitizer returns `KERN_SUCCESS`: VM API may proceed normally
- sanitizer returns not-`KERN_SUCCESS`: VM API shall return immediately
  - sanitizer returns `VM_ERR_RETURN_NOW`: VM API shall return `KERN_SUCCESS` now
  - sanitizer returns any other error code: VM API shall return that error now
The mapping of `VM_ERR_RETURN_NOW` to `KERN_SUCCESS` is performed by
`vm_sanitize_get_kern_return`.

### How to: add a new sanitizer or sanitized type

When a new type needs sanitization, use one of the following macros to declare
and define the encapsulated opaque version:
- `VM_GENERATE_UNSAFE_ADDR`: Should be used for a new variant that represents
  address or offset
- `VM_GENERATE_UNSAFE_SIZE`: Should be used for a new variant that represents
  size
- `VM_GENERATE_UNSAFE_TYPE`: Should be used for other types that are not
  address or size. For example, this macro is currently used to define the
  opaque protections type `vm_prot_ut`.

These opaque types are declared in `vm_types_unsafe.h`. There are also some
variants of these macros for specific purposes:
- 32 bit variants like `VM_GENERATE_UNSAFE_ADDR32` should be used for 32bit
  variants of address, offset and size.
- BSD variants like `VM_GENERATE_UNSAFE_BSD_ADDR` for types that are
  specifically used in the BSD subsystem and not in mach (for example:
  caddr_t).
- EXT variants like `VM_GENERATE_UNSAFE_EXT` should not be used directly. They
  are intermediate implementation macros.
- `VM_GENERATE_UNSAFE_WRAPPER` is a special macro that is needed to avoid
  compiler errors when pointers of opaque types of a specific kind are
  interchangeably used as pointer of another opaque type of the same kind for
  example:
  ```
  mach_vm_offset_ut *offset;
  ...
  mach_vm_address_ut *ptr = offset;
  ```
  These macros define a common opaque type for the entire kind that other
  `_ADDR`/`_SIZE` macros redirect to.
  ```
  VM_GENERATE_UNSAFE_WRAPPER(uint64_t, vm_addr_struct_t);
  ```
  generates the common opaque type for address and offset. All the `_ADDR`
  macros define respective opaque types as a typedef of
  `vm_addr_struct_t`.
  ```
  VM_GENERATE_UNSAFE_ADDR(mach_vm_address_t, mach_vm_address_ut);
  ```
  typedefs `mach_vm_address_ut` as a `vm_addr_struct_t`.

### How to: add sanitization to new VM API

Once the opaque type is available to use, modify the respective
declaration/definition of the entry point to use the opaque types.

#### Opaque types in function prototype

##### Adoption in MIG

For APIs that are exposed via MIG, adopting the new opaque type in the
API requires some additional steps as we want the opaque types to only appear
in the kernel headers, leaving the userspace headers unchanged.
- Associate the safe type with its unsafe type using `VM_UNSAFE_TYPE` or
  `VM_TYPE_SAFE_UNSAFE` macros. For example:
  ```
  type mach_vm_address_t = uint64_t VM_UNSAFE_TYPE(mach_vm_address_ut);
  ```
  will cause MIG to use the original type `mach_vm_address_t` in the userspace
  headers that are generated by MIG, but overload with the unsafe type
  `mach_vm_address_ut` for kernel headers.
  Similarly,
  ```
  type pointer_t = ^array[] of MACH_MSG_TYPE_BYTE
	VM_TYPE_SAFE_UNSAFE(vm_offset_t, pointer_ut);
  ```
  replaces `pointer_t` with `vm_offset_t` in userspace headers
  and `pointer_ut` in kernel headers.
- Ensure that `VM_KERNEL_SERVER` is defined at the top of the defs file before
  any includes.
- Adopt the opaque types in the function definition present in the `.c` file.
  ```
  kern_return_t
  mach_vm_read(
    	vm_map_t                map,
    	mach_vm_address_ut      addr,
    	mach_vm_size_ut         size,
    	pointer_ut             *data_u,
    	mach_msg_type_number_t *data_size)
  ```

##### Adoption in syscalls

- Ensure that you have created the opaque types needed by the BSD subsystem
  using `VM_GENERATE_UNSAFE_BSD_*` in `osfmk/mach/vm_types_unsafe.h`.
- Add the new opaque type to `sys/_types/*` or `bsd/<arm or i386>/types.h`.
  `caddr_ut` was added to `bsd/sys/_types/_caddr_t.h` and `user_addr_ut` was
  added to `bsd/arm/types.h` and `bsd/i386/types.h`. When adding an opaque for
  `caddr_t` you may also need to add opaque types for corresponding types like
  `user_addr_t` as the syscall generated use those types.
- Also add the types to `libsyscall/xcodescripts/create-syscalls.pl`.
- Adopt the opaque type in the API in `syscalls.master`.
  ```
  203	AUE_MLOCK	ALL	{ int mlock(caddr_ut addr, size_ut len); }
  ```
  `mlock` uses opaque type `caddr_ut` for its address and `size_ut` for its
  size.
- Modify `bsd/kern/makesyscalls.sh` to handle the new types added.

##### Adoption in mach traps

Function prototypes aren't generated automatically for mach traps as is the
case for syscalls. Therefore we need to modify the mach trap manually to use
the opaque type in `osfmk/mach/mach_traps.h`.
```
struct _kernelrpc_mach_vm_deallocate_args {
	PAD_ARG_(mach_port_name_t, target);     /* 1 word */
	PAD_ARG_(mach_vm_address_ut, address);  /* 2 words */
	PAD_ARG_(mach_vm_size_ut, size);        /* 2 words */
};                                              /* Total: 5 */
extern kern_return_t _kernelrpc_mach_vm_deallocate_trap(
	struct _kernelrpc_mach_vm_deallocate_args *args);
```
#### Perform sanitization

Now that the internal function definitions see the opaque types, we need to
perform the required sanitization. If multiple entry points call the same
internal function, pass along the unsafe value and perform the check at the
best choke point further down. For example the best choke point for the
following APIs was `vm_map_copyin_internal`:
- `mach_vm_read`
- `vm_read`
- `mach_vm_read_list`
- `vm_read_list`
- `vm_map_copyin`
- `mach_vm_read_overwrite`
- `mach_vm_copy`

Once you have determined the right choke point create a
`<function name>_sanitize` function that will sanitize all opaque types and
return their unwrapped safe values. In this function you should call the
sanitization functions provided in `vm_sanitize.c` to validate all opaque
types adopted by the API. If you added a new type that doesn't have a
corresponding sanitization function in `vm_sanitize.c`, please add one.
For existing types, try to reuse the functions provided instead of
writing new ones with specific purposes. `vm_sanitize.c` is meant to
contain the basic blocks that could be chained to meet your specific
requirements.

##### Adding new functions to vm_sanitize.c

- Mark function with `__attribute__((always_inline,
  warn_unused_result))`.
- Ensure that you return safe values on failure for all opaque types that
  were supposed to be sanitized by the function.

#### Enforcement

For files outside `osfmk/vm` and `bsd/vm` that need to see the opaque type
add the following to their `conf/Makefile.template`:
```
kern_mman.o_CFLAGS_ADD += -DVM_UNSAFE_TYPES
```

### Tests

Most VM API callable from userspace or kexts have tests that pass correct and
incorrect input values, to verify that the functions return the expected error
codes. These tests run every VM function that has sanitized parameters dozens
or hundreds or thousands of times.

The code for these tests is:
- `tests/vm/vm_parameter_validation.c` (test `vm_parameter_validation_user`
for userspace call sites)
- `osfmk/tests/vm_parameter_validation_kern.c` (test
`vm_parameter_validation_kern` for kernel or kext call sites)

The expected error codes returned by these calls are stored in "golden" result
files. If you change the error code of a VM API, or define a new flag bit that
was previously unused, you may need to update the golden results.
See `tests/vm/vm_parameter_validation.c` for instructions.

You can run these tests locally. See `tests/vm/vm_parameter_validation.c`
for instructions.

A *trial* is a single VM function called with a single set of argument values.
For example, `mach_vm_protect(VM_PROT_READ)` with address=0 and size=0 is a
single trial.

A *test* is made up of multiple trials: a single VM function called many
times with many values for one sanitized parameter (or group of related
parameters). For example, `mach_vm_protect(VM_PROT_READ)` with many different
pairs of address and size is a single test. `mach_vm_protect` with a single
valid address+size and many different `vm_prot_t` values is another test.

The trial values in these tests are generally intended to provoke bugs
that the sanitizers are supposed to catch. The list of trial values for
address+size provokes various integer overflows if they are added and/or
rounded. The list of trial values for flags like `vm_prot_t` includes at
least one trial for every possible set bit. The list of trial values for
a sanitized type or group of types is produced by a "generator". Each
trial generator is in `osfmk/tests/vm_parameter_validation.h`.

A test `harness` or `runner` is the loop that runs a VM function with
every trial value, performing any setup necessary and collecting the results.
These function names start with `test_`. For example,
`test_mach_with_allocated_vm_prot_t` runs `vm_prot_t` trials of a VM API,
each time passing it the address and size of a valid allocation and a
different `vm_prot_t` value. This particular runner is used by some tests of
`mach_vm_protect`, `mach_vm_wire`, and others.

The output of all trials in one test is collected as `results_t`, storing the
name of the test, the name of each trial, and the error code from each trial.
The "error code" is also used for trial outcomes that are not return values
from the VM API. For example, value `PANIC` means the trial was deliberately
not executed because if it were it would have panicked and the test machinery
can't handle that.

After each test the collected results are processed. Normally this means
comparing them to the expected results from the golden files. Test results
may also be used to generate new golden files. Test results may also be
dumped to console in their entirety. You can pipe dumped output to
`tools/format_vm_parameter_validation.py`, which knows how to pretty-print
some things.

These tests are intended to exercise every kernel entry point from userspace
directly, both MIG and syscall, even for functions that have no access via
Libsystem or that Libsystem intercepts. For MIG entry points we generate our
own MIG call sites; see `tests/Makefile` for details. For syscall entry points
we sometimes call a `__function_name` entry point exported by Libsystem that
is more direct than `function_name` would be. Examples: `__mmap`, `__msync`,
`__msync_nocancel`.

There are two sets of kernel entrypoints that are not exercised by these tests
today:
1. the MIG entrypoints that use 32-bit addresses, on platforms other than
watchOS. These kernels respond to these MIG messages but Libsystem never sends
them. We reviewed the vm32 implementations and decided they were safe and
unlikely to do unsanitary things with the input values before passing them
to VM API that perform sanitizations. These entrypoints should be disabled
(rdar://124030574).
2. the `kernelrpc` trap alternatives to some MIG entrypoints. We reviewed
the trap implementations and decided they were safe and unlikely to do
unsanitary things with the input values before passing them to VM API that
perform sanitizations.

### How to: add a new test

You may need to write new tests in `vm_parameter_validation` if you do
one of the following:
- write a new VM API function (for userspace or kexts) that has parameters of
sanitized types
- implement sanitization in an existing VM API function for a parameter that
was not previously sanitized

Step 1: are you testing userspace callers (`tests/vm/vm_parameter_validation.c`),
kernel/kext callers (`osfmk/tests/vm_parameter_validation_kern.c`), or both?
If you are testing both kernel and userspace you may be able to share much of
the implementation in the common file `osfmk/tests/vm_parameter_validation.h`.

Step 2: decide what functions you are testing. Each API function with sanitized
parameters get at least one test. Some functions are divided into multiple
independent tests because the function has multiple modes of operation that
use different parameter validation paths internally. For example,
`mach_vm_allocate(VM_FLAGS_FIXED)` and `mach_vm_allocate(VM_FLAGS_ANYWHERE)`
each get their own set of tests as if they were two different functions,
because each handles their `addr/size` parameters differently.

Step 3: decide what parameters you are testing. Each sanitized parameter or
group of related parameters gets its own test. For example, `mach_vm_protect`
has two parameter tests to perform, one for the protection parameter and one
for the address and size parameters together. The sanitization of address and
size are intertwined (we check for overflow of address+size), so they are
tested together. The sanitization of the protection parameter is independent
of the address and size, so it is tested separately.

Step 4: for each parameter or group of parameters, decide what trial values
should be tested. The trials should be exhaustive for small values, and
exercise edge cases and invalid state for large values and interconnected
values. `vm_prot_t` is exhaustive at the bit level (each bit is set in at
least one trial) and probes edge cases like `rwx`. Address and size trials
probe for overflows when the values are added and/or rounded to page sizes.
Choose existing trial value generators for your parameters, or write new
generators if you want a new type or different values for an existing type.
Note that the trial name strings produced by the generator are used by
`tools/format_vm_parameter_validation.py` to pretty-print your output;
you may even want to edit that script to recognize new things from your
code. The trial names are also used in the golden files; each trial
name must be unique within a single test.

Step 5: for each test, decide what setup is necessary for the test or for
each trial in the test. Choose an existing test running or write a new
runner with that setup and those trials. The test runner loops through
the trial values produced by the trial generators above, performs the
required setup for the test or for each trial, and calls the function
to be tested. If there is an existing VM API with similar setup or
similar parameters to yours then you can use the same runner or implement
a variation on that runner.

Step 6: if your VM API function has out parameters, test that they are
modified or not modified as expected. This is not strictly related to
parameter sanitization, but the sanitization error paths often have
inconsistent out parameter handling so these tests are a convenient
place to verify the desired behavior.

Step 7: call all of your new tests from the top-level test functions
`vm_parameter_validation_kern_test` and `vm_parameter_validation_user`.
Wrap your calls in the same processing and deallocation functions as the
other tests. You should not need to modify either of them. Note that string
used to label the test (with the function and parameters being tested) is
used by the pretty-printing in `tools/format_vm_parameter_validation.py`
so choose it wisely; you may even want to edit that script to recognize
new things from your code. The test name is also recorded in the golden
files; each test name must be unique.

Step 8: run your new tests and verify that the patterns of success and
error are what you want. `tools/format_vm_parameter_validation.py` can
pretty-print some of these outputs which makes them easier to examine.
Make sure you test the platforms with unusual behavior, such as Intel
and Rosetta where page sizes are different. See
`tests/vm/vm_parameter_validation.c` for instructions on how to run your
tests in BATS or locally.

Step 9: if you are adding sanitization to an existing VM API, decide if
you need error code compatibility handling. Run your new test before and
after your new sanitization code is in place and compare the output from
`DUMP_RESULTS=1`. If your new sanitization has changed the function's
error code behavior then you may want to write error code compatibility
rewrites and/or telemetry for binary compatibility.

Step 10: update the "golden" files of expected results. This is done last
when you are confident that your sanitization and tests are complete and
stable. See `tests/vm/vm_parameter_validation.c` for instructions.

# macOS Security Compliance Project: Configure Audit Log Files to Not Contain Access Control Lists

The audit log files _MUST_ not contain access control lists (ACLs).

This rule ensures that audit information and audit files are configured to be readable and writable only by system administrators, thereby preventing unauthorized access, modification, and deletion of files.

## Check

```
/bin/ls -le "/var/audit" | /usr/bin/awk '{print $1}' | /usr/bin/grep -c ":"
```

## Fix

```
/bin/chmod -RN /var/audit
```

# macOS Security Compliance Project: Configure Audit Log Folder to Not Contain Access Control Lists

The audit log folder _MUST_ not contain access control lists (ACLs).

Audit logs contain sensitive data about the system and users. This rule ensures that the audit service is configured to create log folders that are readable and writable only by system administrators in order to prevent normal users from reading audit logs.

## Check

```
/bin/ls -lde /var/audit | /usr/bin/awk '{print $1}' | /usr/bin/grep -c ":"
```

## Fix

```
/bin/chmod -N /var/audit
```

# macOS Security Compliance Project: Alert Audit Processing Failure

It is critical for the appropriate personnel to be aware if a system is at risk of failing to process audit logs as required. Without this notification, the security personnel may be unaware of an impending failure of the audit capability, and system operation may be adversely affected. Audit processing failures include software/hardware errors, failures in the audit capturing mechanisms, and audit storage capacity being reached or exceeded. This requirement applies to each audit data storage repository (i.e., distinct information system component where audit records are stored), the centralized audit storage capacity of organizations (i.e., all audit data storage repositories combined), or both.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Enable Security Auditing

The information system _MUST_ be configured to generate audit records.

Audit records establish what types of events have occurred, when they occurred, and which users were involved. These records aid an organization in their efforts to establish, correlate, and investigate the events leading up to an outage or attack.

The content required to be captured in an audit record varies based on the impact level of an organization's system. Content that may be necessary to satisfy this requirement includes, for example, time stamps, source addresses, destination addresses, user identifiers, event descriptions, success/fail indications, filenames involved, and access or flow control rules invoked.

The information system initiates session audits at system start-up.

NOTE: Security auditing is NOT enabled by default on macOS 14 and later.

## Check

```
LAUNCHD_RUNNING=$(/bin/launchctl print system | /usr/bin/grep -c -E '\tcom.apple.auditd')
AUDITD_RUNNING=$(/usr/sbin/audit -c | /usr/bin/grep -c "AUC_AUDITING")
if [[ $LAUNCHD_RUNNING == 1 ]] && [[ -e /etc/security/audit_control ]] && [[ $AUDITD_RUNNING == 1 ]]; then
  echo "pass"
else
  echo "fail"
fi
```

## Fix

```
if [[ ! -e /etc/security/audit_control ]] && [[ -e /etc/security/audit_control.example ]];then
  /bin/cp /etc/security/audit_control.example /etc/security/audit_control
fi

/bin/launchctl enable system/com.apple.auditd
/bin/launchctl bootstrap system /System/Library/LaunchDaemons/com.apple.auditd.plist
/usr/sbin/audit -i
```

# macOS Security Compliance Project: Configure Audit Capacity Warning

The audit service _MUST_ be configured to notify the system administrator when the amount of free disk space remaining reaches an organization defined value.

This rule ensures that the system administrator is notified in advance that action is required to free up more disk space for audit logs.

## Check

```
/usr/bin/awk -F: '/^minfree/{print $2}' /etc/security/audit_control
```

## Fix

```
/usr/bin/sed -i.bak 's/.*minfree.*/minfree:$ODV/' /etc/security/audit_control; /usr/sbin/audit -s
```

# macOS Security Compliance Project: Configure Audit_Control to Not Contain Access Control Lists

/etc/security/audit_control _MUST_ not contain Access Control Lists (ACLs).

## Check

```
if [[ -e /etc/security/audit_control ]]; then /bin/ls -le /etc/security/audit_control | /usr/bin/awk '{print $1}' | /usr/bin/grep -c ":"; else echo 1; fi
```

## Fix

```
/bin/chmod -N /etc/security/audit_control
```

# macOS Security Compliance Project: Configure Audit_Control Group to Wheel

/etc/security/audit_control _MUST_ have the group set to wheel.

## Check

```
/bin/ls -dn /etc/security/audit_control | /usr/bin/awk '{print $4}'
```

## Fix

```
/usr/bin/chgrp wheel /etc/security/audit_control
```

# macOS Security Compliance Project: Configure Audit_Control Owner to Mode 440 or Less Permissive

/etc/security/audit_control _MUST_ be configured so that it is readable only by the root user and group wheel.

## Check

```
if [[ -e /etc/security/audit_control ]]; then /bin/ls -l /etc/security/audit_control | /usr/bin/awk '!/-r--[r-]-----|current|total/{print $1}' | /usr/bin/wc -l | /usr/bin/xargs; else echo 1; fi
```

## Fix

```
/bin/chmod 440 /etc/security/audit_control
```

# macOS Security Compliance Project: Configure Audit_Control Owner to Root

/etc/security/audit_control _MUST_ have the owner set to root.

## Check

```
/bin/ls -dn /etc/security/audit_control | /usr/bin/awk '{print $3}'
```

## Fix

```
/usr/sbin/chown root /etc/security/audit_control
```

# macOS Security Compliance Project: Enforce Dual Authorization for Movement and Deletion of Audit Information

All bulk manipulation of audit information should be authorized via automatic processes, and any manual manipulation of audit information should require dual authorization. In addition, dual authorization mechanisms should require the approval of two authorized individuals before being executed.

An authorized user may intentionally or accidentally move or delete audit records without those specific actions being authorized, which would result in the loss of information that could, in the future, be critical for forensic investigation.

To enforce dual authorization before audit information can be moved or deleted, many operating systems can be integrated with enterprise-level auditing mechanisms that meet or exceed this requirement.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Configure System to Shut Down Upon Audit Failure

The audit service _MUST_ be configured to shut down the computer if it is unable to audit system events.

Once audit failure occurs, user and system activity are no longer recorded, and malicious activity could go undetected. Audit processing failures can occur due to software/hardware errors, failures in the audit capturing mechanisms, and audit storage capacity being reached or exceeded.

## Check

```
/usr/bin/awk -F':' '/^policy/ {print $NF}' /etc/security/audit_control | /usr/bin/tr ',' '\n' | /usr/bin/grep -Ec 'ahlt'
```

## Fix

```
/usr/bin/sed -i.bak 's/^policy.*/policy: ahlt,argv/' /etc/security/audit_control; /usr/sbin/audit -s
```

# macOS Security Compliance Project: Configure Audit Log Files Group to Wheel

Audit log files _MUST_ have the group set to wheel.

The audit service _MUST_ be configured to create log files with the correct group ownership to prevent normal users from reading audit logs.

Audit logs contain sensitive data about the system and users. If log files are set to be readable and writable only by system administrators, the risk is mitigated.

## Check

```
/bin/ls -n "/var/audit" | /usr/bin/awk '{s+=$4} END {print s}'
```

## Fix

```
/usr/bin/chgrp -R wheel /var/audit/*
```

# macOS Security Compliance Project: Configure Audit Log Files to Mode 440 or Less Permissive

The audit service _MUST_ be configured to create log files that are readable only by the root user and group wheel. To achieve this, audit log files _MUST_ be configured to mode 440 or less permissive; thereby preventing normal users from reading, modifying or deleting audit logs.

## Check

```
/bin/ls -l $(/usr/bin/grep '^dir' /etc/security/audit_control | /usr/bin/awk -F: '{print $2}') | /usr/bin/awk '!/-r--r-----|current|total/{print $1}' | /usr/bin/wc -l | /usr/bin/tr -d ' '
```

## Fix

```
/bin/chmod 440 /var/audit/*
```

# macOS Security Compliance Project: Configure Audit Log Files to be Owned by Root

Audit log files _MUST_ be owned by root.

The audit service _MUST_ be configured to create log files with the correct ownership to prevent normal users from reading audit logs.

Audit logs contain sensitive data about the system and users. If log files are set to only be readable and writable by system administrators, the risk is mitigated.

## Check

```
/bin/ls -n "/var/audit" | /usr/bin/awk '{s+=$3} END {print s}'
```

## Fix

```
/usr/sbin/chown -R root /var/audit/*
```

# macOS Security Compliance Project: Configure System to Audit All Authorization and Authentication Events

The auditing system _MUST_ be configured to flag authorization and authentication (aa) events.

Authentication events contain information about the identity of a user, server, or client. Authorization events contain information about permissions, rights, and rules. If audit records do not include aa events, it is difficult to identify incidents and to correlate incidents to subsequent events.

Audit records can be generated from various components within the information system (e.g., via a module or policy filter).

## Check

```
/usr/bin/awk -F':' '/^flags/ { print $NF }' /etc/security/audit_control | /usr/bin/tr ',' '\n' | /usr/bin/grep -Ec 'aa'
```

## Fix

```
/usr/bin/grep -qE "^flags.*[^-]aa" /etc/security/audit_control || /usr/bin/sed -i.bak '/^flags/ s/$/,aa/' /etc/security/audit_control; /usr/sbin/audit -s
```

# macOS Security Compliance Project: Configure System to Audit All Administrative Action Events

The auditing system _MUST_ be configured to flag administrative action (ad) events.

Administrative action events include changes made to the system (e.g. modifying authentication policies). If audit records do not include ad events, it is difficult to identify incidents and to correlate incidents to subsequent events.

Audit records can be generated from various components within the information system (e.g., via a module or policy filter).

The information system audits the execution of privileged functions.

NOTE: We recommend changing the line "43127:AUE_MAC_SYSCALL:mac_syscall(2):ad" to "43127:AUE_MAC_SYSCALL:mac_syscall(2):zz" in the file /etc/security/audit_event. This will prevent sandbox violations from being audited by the ad flag.

## Check

```
/usr/bin/awk -F':' '/^flags/ { print $NF }' /etc/security/audit_control | /usr/bin/tr ',' '\n' | /usr/bin/grep -Ec 'ad'
```

## Fix

```
/usr/bin/grep -qE "^flags.*[^-]ad" /etc/security/audit_control || /usr/bin/sed -i.bak '/^flags/ s/$/,ad/' /etc/security/audit_control; /usr/sbin/audit -s
```

# macOS Security Compliance Project: Configure System to Audit All Failed Program Execution on the System

The audit system _MUST_ be configured to record enforcement actions of access restrictions, including failed program execute (-ex) attempts.

Enforcement actions are the methods or mechanisms used to prevent unauthorized access and/or changes to configuration settings. One common and effective enforcement action method is using program execution restrictions (e.g., denying users access to execute certain processes).

This configuration ensures that audit lists include events in which program execution has failed.
Without auditing the enforcement of program execution, it is difficult to identify attempted attacks, as there is no audit trail available for forensic investigation.

## Check

```
/usr/bin/awk -F':' '/^flags/ { print $NF }' /etc/security/audit_control | /usr/bin/tr ',' '\n' | /usr/bin/grep -Ec '\-ex'
```

## Fix

```
/usr/bin/grep -qE "^flags.*-ex" /etc/security/audit_control || /usr/bin/sed -i.bak '/^flags/ s/$/,-ex/' /etc/security/audit_control; /usr/sbin/audit -s
```

# macOS Security Compliance Project: Configure System to Audit All Deletions of Object Attributes

The audit system _MUST_ be configured to record enforcement actions of attempts to delete file attributes (fd).

***Enforcement actions are the methods or mechanisms used to prevent unauthorized changes to configuration settings. One common and effective enforcement action method is using access restrictions (i.e., denying modifications to a file by applying file permissions).

This configuration ensures that audit lists include events in which enforcement actions prevent attempts to delete a file.

Without auditing the enforcement of access restrictions, it is difficult to identify attempted attacks, as there is no audit trail available for forensic investigation.

## Check

```
/usr/bin/awk -F':' '/^flags/ { print $NF }' /etc/security/audit_control | /usr/bin/tr ',' '\n' | /usr/bin/grep -Ec '\-fd'
```

## Fix

```
/usr/bin/grep -qE "^flags.*-fd" /etc/security/audit_control || /usr/bin/sed -i.bak '/^flags/ s/$/,-fd/' /etc/security/audit_control;/usr/sbin/audit -s
```

# macOS Security Compliance Project: Configure System to Audit All Changes of Object Attributes

The audit system _MUST_ be configured to record enforcement actions of attempts to modify file attributes (fm).

Enforcement actions are the methods or mechanisms used to prevent unauthorized changes to configuration settings. One common and effective enforcement action method is using access restrictions (i.e., modifications to a file by applying file permissions).

This configuration ensures that audit lists include events in which enforcement actions attempts to modify a file.

Without auditing the enforcement of access restrictions, it is difficult to identify attempted attacks, as there is no audit trail available for forensic investigation.

## Check

```
/usr/bin/awk -F':' '/^flags/ { print $NF }' /etc/security/audit_control | /usr/bin/tr ',' '\n' | /usr/bin/grep -Ec '^fm'
```

## Fix

```
/usr/bin/grep -qE "^flags.*fm" /etc/security/audit_control || /usr/bin/sed -i.bak '/^flags/ s/$/,fm/' /etc/security/audit_control;/usr/sbin/audit -s
```

# macOS Security Compliance Project: Configure System to Audit All Failed Change of Object Attributes

The audit system _MUST_ be configured to record enforcement actions of failed attempts to modify file attributes (-fm).

Enforcement actions are the methods or mechanisms used to prevent unauthorized changes to configuration settings. One common and effective enforcement action method is using access restrictions (i.e., denying modifications to a file by applying file permissions).

This configuration ensures that audit lists include events in which enforcement actions prevent attempts to modify a file.

Without auditing the enforcement of access restrictions, it is difficult to identify attempted attacks, as there is no audit trail available for forensic investigation.

## Check

```
/usr/bin/awk -F':' '/^flags/ { print $NF }' /etc/security/audit_control | /usr/bin/tr ',' '\n' | /usr/bin/grep -Ec '\-fm'
```

## Fix

```
/usr/bin/grep -qE "^flags.*-fm" /etc/security/audit_control || /usr/bin/sed -i.bak '/^flags/ s/$/,-fm/' /etc/security/audit_control;/usr/sbin/audit -s
```

# macOS Security Compliance Project: Configure System to Audit All Failed Read Actions on the System

The audit system _MUST_ be configured to record enforcement actions of access restrictions, including failed file read (-fr) attempts.

Enforcement actions are the methods or mechanisms used to prevent unauthorized access and/or changes to configuration settings. One common and effective enforcement action method is using access restrictions (e.g., denying access to a file by applying file permissions).

This configuration ensures that audit lists include events in which enforcement actions prevent attempts to read a file.

Without auditing the enforcement of access restrictions, it is difficult to identify attempted attacks, as there is no audit trail available for forensic investigation.

## Check

```
/usr/bin/awk -F':' '/^flags/ { print $NF }' /etc/security/audit_control | /usr/bin/tr ',' '\n' | /usr/bin/grep -Ec '\-fr'
```

## Fix

```
/usr/bin/grep -qE "^flags.*-fr" /etc/security/audit_control || /usr/bin/sed -i.bak '/^flags/ s/$/,-fr/' /etc/security/audit_control;/usr/sbin/audit -s
```

# macOS Security Compliance Project: Configure System to Audit All Failed Write Actions on the System

The audit system _MUST_ be configured to record enforcement actions of access restrictions, including failed file write (-fw) attempts.

Enforcement actions are the methods or mechanisms used to prevent unauthorized access and/or changes to configuration settings. One common and effective enforcement action method is using access restrictions (e.g., denying users access to edit a file by applying file permissions).

This configuration ensures that audit lists include events in which enforcement actions prevent attempts to change a file.

Without auditing the enforcement of access restrictions, it is difficult to identify attempted attacks, as there is no audit trail available for forensic investigation.

## Check

```
/usr/bin/awk -F':' '/^flags/ { print $NF }' /etc/security/audit_control | /usr/bin/tr ',' '\n' | /usr/bin/grep -Ec '\-fw'
```

## Fix

```
/usr/bin/grep -qE "^flags.*-fw" /etc/security/audit_control || /usr/bin/sed -i.bak '/^flags/ s/$/,-fw/' /etc/security/audit_control;/usr/sbin/audit -s
```

# macOS Security Compliance Project: Configure System to Audit All Log In and Log Out Events

The audit system _MUST_ be configured to record all attempts to log in and out of the system (lo).

Frequently, an attacker that successfully gains access to a system has only gained access to an account with limited privileges, such as a guest account or a service account. The attacker must attempt to change to another user account with normal or elevated privileges in order to proceed. Auditing both successful and unsuccessful attempts to switch to another user account (by way of monitoring login and logout events) mitigates this risk.

The information system monitors login and logout events.

## Check

```
/usr/bin/awk -F':' '/^flags/ { print $NF }' /etc/security/audit_control | /usr/bin/tr ',' '\n' | /usr/bin/grep -Ec '^lo'
```

## Fix

```
/usr/bin/grep -qE "^flags.*[^-]lo" /etc/security/audit_control || /usr/bin/sed -i.bak '/^flags/ s/$/,lo/' /etc/security/audit_control; /usr/sbin/audit -s
```

# macOS Security Compliance Project: Configure Audit Log Folders Group to Wheel

Audit log files _MUST_ have the group set to wheel.

The audit service _MUST_ be configured to create log files with the correct group ownership to prevent normal users from reading audit logs.

Audit logs contain sensitive data about the system and users. If log files are set to be readable and writable only by system administrators, the risk is mitigated.

## Check

```
/bin/ls -dn "/var/audit" | /usr/bin/awk '{print $4}'
```

## Fix

```
/usr/bin/chgrp wheel /var/audit
```

# macOS Security Compliance Project: Configure Audit Log Folders to be Owned by Root

Audit log folders _MUST_ be owned by root.

The audit service _MUST_ be configured to create log folders with the correct ownership to prevent normal users from reading audit logs.

Audit logs contain sensitive data about the system and users. If log folders are set to only be readable and writable by system administrators, the risk is mitigated.

## Check

```
/bin/ls -dn "/var/audit" | /usr/bin/awk '{print $3}'
```

## Fix

```
/usr/sbin/chown root /var/audit
```

# macOS Security Compliance Project: Configure Audit Log Folders to Mode 700 or Less Permissive

The audit log folder _MUST_ be configured to mode 700 or less permissive so that only the root user is able to read, write, and execute changes to folders.

Because audit logs contain sensitive data about the system and users, the audit service _MUST_ be configured to mode 700 or less permissive; thereby preventing normal users from reading, modifying or deleting audit logs.

## Check

```
/usr/bin/stat -f %A "/var/audit"
```

## Fix

```
/bin/chmod 700 /var/audit
```

# macOS Security Compliance Project: Off-Load Audit Records

Audit records should be off-loaded onto a different system or media from the system being audited.

Information stored in only one location is vulnerable to accidental or incidental deletion or alteration. Off-loading is a common process in information systems with limited audit storage capacity.

To secure audit records by off-loading, many operating systems can be integrated with enterprise-level auditing mechanisms that meet or exceed this requirement.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Audit Record Reduction and Report Generation

The system _IS_ configured with the ability provide and implement an audit record reduction and report generation capability.

Audit record reduction is a process that manipulates collected audit log information and organizes it into a summary format that is more meaningful to analysts. Audit record reduction and report generation capabilities do not always emanate from the same system or from the same organizational entities that conduct audit logging activities. The audit record reduction capability includes modern data mining techniques with advanced data filters to identify anomalous behavior in audit records. The report generation capability provided by the system can generate customizable reports. Time ordering of audit records can be an issue if the granularity of the timestamp in the record is insufficient.

Audit record reduction and report generation can be done with tools built into macOS such as auditreduce and praudit. These tools are protected by System Integrity Protection (SIP).

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Audit Record Reduction and Report Generation

The macOS should be configured to provide and implement the capability to process, sort, and search audit records for events of interest based on organizationally defined fields.

Events of interest can be identified by the content of audit records, including system resources involved, information objects accessed, identities of individuals, event types, event locations, event dates and times, Internet Protocol addresses involved, or event success or failure. Organizations may define event criteria to any degree of granularity required, such as locations selectable by a general networking location or by specific system component.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Configure Audit Retention to $ODV

The audit service _MUST_ be configured to require records be kept for a organizational defined value before deletion, unless the system uses a central audit record storage facility.

When "expire-after" is set to "$ODV", the audit service will not delete audit logs until the log data criteria is met.

## Check

```
/usr/bin/awk -F: '/expire-after/{print $2}' /etc/security/audit_control
```

## Fix

```
/usr/bin/sed -i.bak 's/^expire-after.*/expire-after:$ODV/' /etc/security/audit_control; /usr/sbin/audit -s
```

# macOS Security Compliance Project: Configure Audit Failure Notification

The audit service _MUST_ be configured to immediately print messages to the console or email administrator users when an auditing failure occurs.

It is critical for the appropriate personnel to be made aware immediately if a system is at risk of failing to process audit logs as required. Without a real-time alert, security personnel may be unaware of a potentially harmful failure in the auditing system's capability, and system operation may be adversely affected.

## Check

```
/usr/bin/grep -c "logger -s -p" /etc/security/audit_warn
```

## Fix

```
/usr/bin/sed -i.bak 's/logger -p/logger -s -p/' /etc/security/audit_warn; /usr/sbin/audit -s
```

# macOS Security Compliance Project: Enforce Multifactor Authentication for Login

The system _MUST_ be configured to enforce multifactor authentication.

All users _MUST_ go through multifactor authentication to prevent unauthenticated access and potential compromise to the system.

IMPORTANT: Modification of Pluggable Authentication Modules (PAM) now require user authorization, or use of a Privacy Preferences Policy Control (PPPC) profile from MDM that authorizes modifying system administrator files or full disk access.

NOTE: /etc/pam.d/login will be automatically modified to its original state following any update or major upgrade to the operating system.

## Check

```
if [[ -d /var/db/ManagedConfigurationFiles/com.apple.pam ]]; then
  /usr/bin/grep -Ec '^(auth\s+sufficient\s+pam_smartcard.so|auth\s+required\s+pam_deny.so)' /var/db/ManagedConfigurationFiles/com.apple.pam/etc/pam.d/login
else
  /usr/bin/grep -Ec '^(auth\s+sufficient\s+pam_smartcard.so|auth\s+required\s+pam_deny.so)' /etc/pam.d/login
fi
```

## Fix

```
/bin/cat > /etc/pam.d/login << LOGIN_END
# login: auth account password session
auth        sufficient    pam_smartcard.so
auth        optional      pam_krb5.so use_kcminit
auth        optional      pam_ntlm.so try_first_pass
auth        optional      pam_mount.so try_first_pass
auth        required      pam_opendirectory.so try_first_pass
auth        required      pam_deny.so
account     required      pam_nologin.so
account     required      pam_opendirectory.so
password    required      pam_opendirectory.so
session     required      pam_launchd.so
session     required      pam_uwtmp.so
session     optional      pam_mount.so
LOGIN_END

/bin/chmod 644 /etc/pam.d/login
/usr/sbin/chown root:wheel /etc/pam.d/login
```

# macOS Security Compliance Project: Enforce Multifactor Authentication for the su Command

The system _MUST_ be configured such that, when the su command is used, multifactor authentication is enforced.

All users _MUST_ go through multifactor authentication to prevent unauthenticated access and potential compromise to the system.

IMPORTANT: Modification of Pluggable Authentication Modules (PAM) now require user authorization, or use of a Privacy Preferences Policy Control (PPPC) profile from MDM that authorizes modifying system administrator files or full disk access.

NOTE: /etc/pam.d/su will be automatically modified to its original state following any update or major upgrade to the operating system.

## Check

```
if [[ -d /var/db/ManagedConfigurationFiles/com.apple.pam ]]; then
  /usr/bin/grep -Ec '^(auth\s+sufficient\s+pam_smartcard.so|auth\s+required\s+pam_rootok.so)' /var/db/ManagedConfigurationFiles/com.apple.pam/etc/pam.d/su
else
  /usr/bin/grep -Ec '^(auth\s+sufficient\s+pam_smartcard.so|auth\s+required\s+pam_rootok.so)' /etc/pam.d/su
fi
```

## Fix

```
/bin/cat > /etc/pam.d/su << SU_END
# su: auth account password session
auth        sufficient    pam_smartcard.so
auth        required      pam_rootok.so
auth        required      pam_group.so no_warn group=admin,wheel ruser root_only fail_safe
account     required      pam_permit.so
account     required      pam_opendirectory.so no_check_shell
password    required      pam_opendirectory.so
session     required      pam_launchd.so
SU_END

# Fix new file ownership and permissions
/bin/chmod 644 /etc/pam.d/su
/usr/sbin/chown root:wheel /etc/pam.d/su
```

# macOS Security Compliance Project: Enforce Multifactor Authentication for Privilege Escalation Through the sudo Command

The system _MUST_ be configured to enforce multifactor authentication when the sudo command is used to elevate privilege.

All users _MUST_ go through multifactor authentication to prevent unauthenticated access and potential compromise to the system.

IMPORTANT: Modification of Pluggable Authentication Modules (PAM) now require user authorization, or use of a Privacy Preferences Policy Control (PPPC) profile from MDM that authorizes modifying system administrator files or full disk access.

NOTE: /etc/pam.d/sudo will be automatically modified to its original state following any update or major upgrade to the operating system.

## Check

```
if [[ -d /var/db/ManagedConfigurationFiles/com.apple.pam ]]; then
  /usr/bin/grep -Ec '^(auth\s+sufficient\s+pam_smartcard.so|auth\s+required\s+pam_deny.so)' /var/db/ManagedConfigurationFiles/com.apple.pam/etc/pam.d/sudo
else
  /usr/bin/grep -Ec '^(auth\s+sufficient\s+pam_smartcard.so|auth\s+required\s+pam_deny.so)' /etc/pam.d/sudo
fi
```

## Fix

```
/bin/cat > /etc/pam.d/sudo << SUDO_END
# sudo: auth account password session
auth        sufficient    pam_smartcard.so
auth        required      pam_opendirectory.so
auth        required      pam_deny.so
account     required      pam_permit.so
password    required      pam_deny.so
session     required      pam_permit.so
SUDO_END

/bin/chmod 444 /etc/pam.d/sudo
/usr/sbin/chown root:wheel /etc/pam.d/sudo
```

# macOS Security Compliance Project: Allow Smartcard Authentication

Smartcard authentication _MUST_ be allowed.

The use of smartcard credentials facilitates standardization and reduces the risk of unauthorized access.

When enabled, the smartcard can be used for login, authorization, and screen saver unlocking.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.security.smartcard')\
.objectForKey('allowSmartCard').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - allowSmartCard: true
  PayloadType: com.apple.security.smartcard
```

# macOS Security Compliance Project: Set Smartcard Certificate Trust to High

The macOS system _MUST_ be configured to block access to users who are no longer authorized (i.e., users with revoked certificates).

To prevent the use of untrusted certificates, the certificates on a smartcard card _MUST_ meet the following criteria: its issuer has a system-trusted certificate, the certificate is not expired, its "valid-after" date is in the past, and it passes Certificate Revocation List (CRL) and Online Certificate Status Protocol (OCSP) checking.

By setting the smartcard certificate trust level to high, the system will execute a hard revocation, i.e., a network connection is required. A verified positive response from the OSCP/CRL server is required for authentication to succeed.

NOTE: Before applying this setting, please see the smartcard supplemental guidance.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.security.smartcard')\
.objectForKey('checkCertificateTrust').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - checkCertificateTrust: 3
  PayloadType: com.apple.security.smartcard
```

# macOS Security Compliance Project: Set Smartcard Certificate Trust to Moderate

The macOS system _MUST_ be configured to block access to users who are no longer authorized (i.e., users with revoked certificates).

To prevent the use of untrusted certificates, the certificates on a smartcard card _MUST_ meet the following criteria: its issuer has a system-trusted certificate, the certificate is not expired, its "valid-after" date is in the past, and it passes Certificate Revocation List (CRL) and Online Certificate Status Protocol (OCSP) checking.

By setting the smartcard certificate trust level to moderate, the system will execute a soft revocation, i.e., if the OCSP/CRL server is unreachable, authentication will still succeed.

NOTE: Before applying this setting, please see the smartcard supplemental guidance.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.security.smartcard')\
.objectForKey('checkCertificateTrust').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - checkCertificateTrust: 2
  PayloadType: com.apple.security.smartcard
```

# macOS Security Compliance Project: Enforce Smartcard Authentication

Smartcard authentication _MUST_ be enforced.

The use of smartcard credentials facilitates standardization and reduces the risk of unauthorized access.

When enforceSmartCard is set to "true", the smartcard must be used for login, authorization, and unlocking the screensaver.

CAUTION: enforceSmartCard will apply to the whole system. No users will be able to login with their password unless the profile is removed or a user is exempt from smartcard enforcement.

NOTE: enforceSmartcard requires allowSmartcard to be set to true in order to work.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.security.smartcard')\
.objectForKey('enforceSmartCard').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - enforceSmartCard: true
  - allowSmartCard: true
  PayloadType: com.apple.security.smartcard
```

# macOS Security Compliance Project: Disable Password Authentication for SSH

If remote login through SSH is enabled, password based authentication _MUST_ be disabled for user login.

All users _MUST_ go through multifactor authentication to prevent unauthenticated access and potential compromise to the system.

NOTE: /etc/ssh/sshd_config will be automatically modified to its original state following any update or major upgrade to the operating system.

## Check

```
/usr/sbin/sshd -G | /usr/bin/grep -Eic '^(passwordauthentication\s+no|kbdinteractiveauthentication\s+no)'
```

## Fix

```
include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')
if [[ -z $include_dir ]]; then
  /usr/bin/sed -i.bk "1s/.*/Include \/etc\/ssh\/sshd_config.d\/\*/" /etc/ssh/sshd_config
fi
echo "passwordauthentication no" >> "${include_dir}01-mscp-sshd.conf"
echo "kbdinteractiveauthentication no" >> "${include_dir}01-mscp-sshd.conf"

for file in $(ls ${include_dir}); do
  if [[ "$file" == "100-macos.conf" ]]; then
      continue
  fi
  if [[ "$file" == "01-mscp-sshd.conf" ]]; then
      break
  fi
  /bin/mv ${include_dir}${file} ${include_dir}20-${file}
done
```

# macOS Security Compliance Project: Disable iCloud Address Book

The macOS built-in Contacts.app connection to Apple's iCloud service _MUST_ be disabled if iCloud is not an authorized service.

Apple's iCloud service does not provide an organization with enough control over the storage and access of data, and, therefore, automated contact synchronization _MUST_ be controlled by an organization approved service.

This requirement helps ensure that organizational contact data is managed in accordance with established security, privacy, access-control, and data governance requirements.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCloudAddressBook")) == false && s.objectIsForcedForKey("allowCloudAddressBook")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCloudAddressBook: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable the System Setting for Apple ID

The system setting for Apple ID _MUST_ be disabled.

Disabling the system setting prevents login to an Apple Account and synchronizing data to Apple's iCloud service.

## Check

```
/usr/bin/profiles show -output stdout-xml | /usr/bin/xmllint --xpath '//key[text()="DisabledSystemSettings"]/following-sibling::*[1]' - | /usr/bin/grep -c "com.apple.systempreferences.AppleIDSettings"
```

## Configuration profile

```
- PayloadContent:
  - DisabledSystemSettings:
    - com.apple.systempreferences.AppleIDSettings
  PayloadType: com.apple.systempreferences
```

# macOS Security Compliance Project: Disable iCloud Bookmarks

The macOS built-in Safari.app bookmark synchronization via the iCloud service _MUST_ be disabled if iCloud is not an authorized service.

Apple's iCloud service does not provide an organization with enough control over the storage and access of data, and, therefore, automated bookmark synchronization _MUST_ be controlled by an organization approved service.

This requirement helps ensure that organizational contact data is managed in accordance with established security, privacy, access-control, and data governance requirements.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCloudBookmarks")) == false && s.objectIsForcedForKey("allowCloudBookmarks")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCloudBookmarks: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable the iCloud Calendar Services

The macOS built-in Calendar.app connection to Apple's iCloud service _MUST_ be disabled, if iCloud is not an authorized service.

Apple's iCloud service does not provide an organization with enough control over the storage and access of data, and, therefore, automated calendar synchronization _MUST_ be controlled by an organization approved service.

This requirement helps ensure that organizational contact data is managed in accordance with established security, privacy, access-control, and data governance requirements.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCloudCalendar")) == false && s.objectIsForcedForKey("allowCloudCalendar")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCloudCalendar: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable iCloud Document Sync

The macOS built-in iCloud document synchronization service _MUST_ be disabled to prevent organizational data from being synchronized to personal or non-approved storage.

Apple's iCloud service does not provide an organization with enough control over the storage and access of data, and, therefore, automated document synchronization _MUST_ be controlled by an organization approved service.

This requirement helps ensure that organizational contact data is managed in accordance with established security, privacy, access-control, and data governance requirements.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCloudDocumentSync")) == false && s.objectIsForcedForKey("allowCloudDocumentSync")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCloudDocumentSync: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable the iCloud Freeform Services

The macOS built-in Freeform.app connection to Apple's iCloud service _MUST_ be disabled, if iCloud is not an authorized service.

Apple's iCloud service does not provide an organization with enough control over the storage and access of data, and, therefore, automated synchronization _MUST_ be controlled by an organization approved service.

This requirement helps ensure that organizational contact data is managed in accordance with established security, privacy, access-control, and data governance requirements.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCloudFreeform")) == false && s.objectIsForcedForKey("allowCloudFreeform")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCloudFreeform: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable iCloud Game Center

This works only with supervised devices and allows to disable Apple Game Center. The rationale is Game Center is using Apple Account and will share data on iCloud based services, therefore, Game Center _MUST_ be disabled.

This setting also prohibits functionality of adding friends to Game Center.

This requirement helps ensure that organizational contact data is managed in accordance with established security, privacy, access-control, and data governance requirements.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowGameCenter")) == false && s.objectIsForcedForKey("allowGameCenter")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowGameCenter: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable iCloud Keychain Sync

The system's ability to automatically synchronize a user's passwords to their iCloud account _MUST_ be disabled, unless the organization has explicitly authorized the use of iCloud as a approved password management service.

Apple's iCloud service does not provide an organization with enough control over the storage and access of data and, therefore, password management and synchronization _MUST_ be controlled by an organization approved service.

This requirement helps ensure that organizational contact data is managed in accordance with established security, privacy, access-control, and data governance requirements.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCloudKeychainSync")) == false && s.objectIsForcedForKey("allowCloudKeychainSync")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCloudKeychainSync: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable iCloud Mail

The macOS built-in Mail.app connection to Apple's iCloud service _MUST_ be disabled, unless the organization has explicitly authorized the use of iCloud as a approved mail management service.

Apple's iCloud service does not provide an organization with enough control over the storage and access of data and, therefore, automated mail synchronization _MUST_ be controlled by an organization approved service.

This requirement helps ensure that organizational contact data is managed in accordance with established security, privacy, access-control, and data governance requirements.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCloudMail")) == false && s.objectIsForcedForKey("allowCloudMail")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCloudMail: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable iCloud Notes

The macOS built-in Notes.app connection to Apple's iCloud service _MUST_ be disabled, unless the organization has explicitly authorized the use of iCloud as a approved notes management service.

Apple's iCloud service does not provide an organization with enough control over the storage and access of data, and, therefore, automated notes synchronization _MUST_ be controlled by an organization approved service.

This requirement helps ensure that organizational contact data is managed in accordance with established security, privacy, access-control, and data governance requirements.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCloudNotes")) == false && s.objectIsForcedForKey("allowCloudNotes")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCloudNotes: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable iCloud Photo Library

The built-in Photos.app's connection to Apple's iCloud service _MUST_ be disabled, unless the organization has explicitly authorized the use of iCloud as a approved photo management service.

Apple's iCloud service does not provide an organization with enough control over the storage and access of data, and, therefore, automated photo synchronization _MUST_ be controlled by an organization approved service.

This requirement helps ensure that organizational photo data is managed in accordance with established security, privacy, access-control, and data governance requirements.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCloudPhotoLibrary")) == false && s.objectIsForcedForKey("allowCloudPhotoLibrary")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCloudPhotoLibrary: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable iCloud Private Relay

Enterprise networks may be required to audit all network traffic by policy, therefore, iCloud Private Relay _MUST_ be disabled.

Network administrators can also prevent the use of this feature by blocking DNS resolution of mask.icloud.com and mask-h2.icloud.com.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCloudPrivateRelay")) == false && s.objectIsForcedForKey("allowCloudPrivateRelay")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCloudPrivateRelay: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable iCloud Reminders

The macOS built-in Reminders.app connection to Apple's iCloud service _MUST_ be disabled, unless the organization has explicitly authorized the use of iCloud as a approved reminder management service.

Apple's iCloud service does not provide an organization with enough control over the storage and access of data, and, therefore, automated reminders synchronization _MUST_ be controlled by an organization approved service.

This requirement helps ensure that organizational photo data is managed in accordance with established security, privacy, access-control, and data governance requirements.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCloudReminders")) == false && s.objectIsForcedForKey("allowCloudReminders")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCloudReminders: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable iCloud Desktop and Document Folder Sync

The macOS system's ability to automatically synchronize a user's desktop and documents folder to their iCloud Drive _MUST_ be disabled, unless the organization has explicitly authorized the use of iCloud as a approved file management service.

Apple's iCloud service does not provide an organization with enough control over the storage and access of data and, therefore, automated file synchronization _MUST_ be controlled by an organization approved service.

This requirement helps ensure that organizational file data is managed in accordance with established security, privacy, access-control, and data governance requirements.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCloudDesktopAndDocuments")) == false && s.objectIsForcedForKey("allowCloudDesktopAndDocuments")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCloudDesktopAndDocuments: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Access Control for Mobile Devices

A mobile device is a computing device that has a small form factor such that it can easily be carried by a single individual; is designed to operate without a physical connection; possesses local, non-removable or removable data storage; and includes a self-contained power source. Mobile device functionality may also include voice communication capabilities, on-board sensors that allow the device to capture information, and/or built-in features for synchronizing local data with remote locations. Examples include smart phones and tablets. Mobile devices are typically associated with a single individual. The processing, storage, and transmission capability of the mobile device may be comparable to or merely a subset of notebook/desktop systems, depending on the nature and intended purpose of the device. Protection and control of mobile devices is behavior or policy-based and requires users to take physical action to protect and control such devices when outside of controlled areas. Controlled areas are spaces for which organizations provide physical or procedural controls to meet the requirements established for protecting information and systems.

Due to the large variety of mobile devices with different characteristics and capabilities, organizational restrictions may vary for the different classes or types of such devices. Usage restrictions and specific implementation guidance for mobile devices include configuration management, device identification and authentication, implementation of mandatory protective software, scanning devices for malicious code, updating virus protection software, scanning for critical software updates and patches, conducting primary operating system (and possibly other resident software) integrity checks, and disabling unnecessary hardware.

Usage restrictions and authorization to connect may vary among organizational systems. For example, the organization may authorize the connection of mobile devices to its network and impose a set of usage restrictions, while a system owner may withhold authorization for mobile device connection to specific applications or impose additional usage restrictions before allowing mobile device connections to a system.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Disable AppleID and Internet Account Modifications

The system _MUST_ disable account modification.

Account modification includes adding additional or modifying internet accounts in Apple Mail, Calendar, Contacts, in the Internet Account System Setting Pane, or the Apple Account System Setting Pane.

This prevents the addition of unauthorized accounts.

[IMPORTANT]
====
Some organizations may allow the use and configuration of the built-in Mail.app, Calendar.app, and Contacts.app for organizational communication. Information System Security Officers (ISSOs) may make the risk-based decision not to disable the Internet Accounts System Preference pane to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowAccountModification")) == false && s.objectIsForcedForKey("allowAccountModification")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowAccountModification: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable AirDrop

AirDrop _MUST_ be disabled to prevent file transfers to or from unauthorized devices.
AirDrop allows users to share and receive files from other nearby Apple devices.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowAirDrop")) == false && s.objectIsForcedForKey("allowAirDrop")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowAirDrop: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Allow Information Transfer with Other Operating Systems

The information system _IS_ configured to allow the transfer of information to and from other operating systems and users.

The macOS is a UNIX 03-compliant operating system, which allows owners of object to have discretion over who should be authorized to access information.

link:https://developer.apple.com/library/archive/documentation/Security/Conceptual/AuthenticationAndAuthorizationGuide/Permissions/Permissions.html[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Disable the Ability to Install PreRelease Software

Beta software may contain features that could lead to the compromise of sensitive information or provide a vector for the attack on a network.

## Check

```
/usr/bin/plutil -convert json /var/db/softwareupdate/SoftwareUpdateDDMStatePersistence.plist -o - | /usr/bin/jq --raw-output .'SUCorePersistedStatePolicyFields.SUCoreDDMDeclarationGlobalSettings.programEnrollment'
```

# macOS Security Compliance Project: Must Use an Approved Antivirus Program

An approved antivirus product _MUST_ be installed and configured to run.

Malicious software can establish a base on individual desktops and servers. Employing an automated mechanism to detect this type of software will aid in elimination of the software from the operating system.'

## Check

```
/usr/bin/xprotect status | /usr/bin/grep -cE "(launch scans: enabled|background scans: enabled)"
```

## Fix

```
/bin/launchctl load -w /Library/Apple/System/Library/LaunchDaemons/com.apple.XProtect.daemon.scan.plist
/bin/launchctl load -w /Library/Apple/System/Library/LaunchDaemons/com.apple.XprotectFramework.PluginService.plist
```

# macOS Security Compliance Project: Disable Apple Intelligence Private Cloud Compute

Apple Intelligence Private Cloud Compute sends data to off-device infrastructure that is not directly controlled by the organization. Therefore, Apple Intelligence features that rely on off-device processing _MUST_ be disabled unless explicitly approved by the organization.

This requirement helps ensure that organizational data is managed in accordance with established security, privacy, access-control, and data governance requirements.

Data may be sent to Apple Intelligence Private Cloud Compute even when Apple's provided controls around Apple Intelligence are disabled. Therefore, organizations should ensure that Apple Intelligence Private Cloud Compute is disabled by blocking access to the following domains:
- apple-relay.apple.com
- apple-relay.fastly-edge.com
- apple-relay.cloudflare.com
- cp4.cloudflare.com

## Check

```
apple_intelligence_servers=("127.0.0.1 apple-relay.cloudflare.com" "127.0.0.1 apple-relay.fastly-edge.com" "127.0.0.1 cp4.cloudflare.com" "127.0.0.1 apple-relay.apple.com")
total=0
for config in "${apple_intelligence_servers[@]}"; do
  total=$(expr $(/usr/bin/grep -i -c "^$config" /etc/hosts) + $total)
done
echo $total
```

## Fix

```
note="### Apple Intelligence Private Cloud Compute is disabled by the organization (apple-relay, cp4.cloudflare.com, etc). Added by the mSCP ###"
apple_intelligence_servers=("127.0.0.1 apple-relay.cloudflare.com" "127.0.0.1 apple-relay.fastly-edge.com" "127.0.0.1 cp4.cloudflare.com" "127.0.0.1 apple-relay.apple.com")

host_file="/etc/hosts"

if ! /usr/bin/grep -qxF "$note" "$host_file" 2>/dev/null; then
  echo "$note" >> "$host_file"
fi
for config in "${apple_intelligence_servers[@]}"; do
  if ! /usr/bin/grep -q -i "^$config" $host_file 2>/dev/null; then
    /usr/bin/grep -qxF "^$config" "/etc/hosts" 2>/dev/null || echo "$config" >> "/etc/hosts"
  fi
done
```

# macOS Security Compliance Project: Disable Apple ID Setup during Setup Assistant

The prompt for Apple ID setup during Setup Assistant _MUST_ be disabled.

macOS will automatically prompt new users to set up an Apple ID while they are going through Setup Assistant if this is not disabled, misleading new users to think they need to create Apple ID accounts upon their first login.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.SetupAssistant.managed"); (ObjC.unwrap(s.objectForKey("SkipSetupItems").containsObject("AppleID")) == true && s.objectIsForcedForKey("SkipSetupItems")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - SkipSetupItems:
    - AppleID
  PayloadType: com.apple.SetupAssistant.managed
```

# macOS Security Compliance Project: Ensure Separate Execution Domain for Processes

The inherent configuration of the macOS _IS_ in compliance as Apple has implemented multiple features Mandatory access controls (MAC), System Integrity Protection (SIP), and application sandboxing.

link:https://support.apple.com/guide/security/system-integrity-protection-secb7ea06b49/web[]

link:https://developer.apple.com/library/archive/documentation/Security/Conceptual/AppSandboxDesignGuide/AboutAppSandbox/AboutAppSandbox.html[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Configure Apple System Log Files Owned by Root and Group to Wheel

The Apple System Logs (ASL) _MUST_ be owned by root.

ASL logs contain sensitive data about the system and users. If ASL log files are set to only be readable and writable by system administrators, the risk is mitigated.

## Check

```
/usr/bin/awk 'FNR==1{b=(FILENAME=="/etc/asl.conf")?"/var/log/":"/var/log/module/" substr(FILENAME,10) "/"} $1==">"{print (($2 ~ /^\//)?$2:b $2)}' /etc/asl.conf /etc/asl/* 2>/dev/null | /usr/bin/sort -u | while IFS= read -r p; do [ -f "$p" ] && [ ! -L "$p" ] && /usr/bin/find "$p" \( ! -user root -o ! -group wheel \) -print; done | /usr/bin/wc -l | /usr/bin/tr -d ' '
```

## Fix

```
/usr/bin/awk 'FNR==1{b=(FILENAME=="/etc/asl.conf")?"/var/log/":"/var/log/module/" substr(FILENAME,10) "/"} $1==">"{print (($2 ~ /^\//)?$2:b $2)}' /etc/asl.conf /etc/asl/* 2>/dev/null | /usr/bin/sort -u | while IFS= read -r p; do [ -f "$p" ] && [ ! -L "$p" ] && /usr/sbin/chown root:wheel "$p"; done
```

# macOS Security Compliance Project: Configure Apple System Log Files To Mode 640 or Less Permissive

The Apple System Logs (ASL) _MUST_ be configured to be writable by root and readable only by the root user and group wheel. To achieve this, ASL log files _MUST_ be configured to mode 640 permissive or less; thereby preventing normal users from reading, modifying or deleting audit logs. System logs frequently contain sensitive information that could be used by an attacker. Setting the correct permissions mitigates this risk.

## Check

```
/usr/bin/awk 'FNR==1{b=(FILENAME=="/etc/asl.conf")?"/var/log/":"/var/log/module/" substr(FILENAME,10) "/"} $1==">"{print (($2 ~ /^\//)?$2:b $2)}' /etc/asl.conf /etc/asl/* 2>/dev/null | /usr/bin/sort -u | while IFS= read -r p; do [ -f "$p" ] && [ ! -L "$p" ] && /usr/bin/find "$p" ! -perm 640 -print; done | /usr/bin/wc -l | /usr/bin/tr -d ' '
```

## Fix

```
/usr/bin/awk 'FNR==1{b=(FILENAME=="/etc/asl.conf")?"/var/log/":"/var/log/module/" substr(FILENAME,10) "/"} $1==">"{print (($2 ~ /^\//)?$2:b $2)}' /etc/asl.conf /etc/asl/* 2>/dev/null | /usr/bin/sort -u | while IFS= read -r p; do [ -f "$p" ] && [ ! -L "$p" ] && /bin/chmod 640 "$p"; done
```

# macOS Security Compliance Project: Must Authenticate Before Establishing a Connection

Organizational devices requiring unique device-to-device identification and authentication may be defined by type, by device, or by a combination of type/device. Information systems typically use either shared known information (e.g., Media Access Control [MAC] or Transmission Control Protocol/Internet Protocol [TCP/IP] addresses) for device identification or organizational authentication solutions (e.g., IEEE 802.1x and Extensible Authentication Protocol [EAP], Radius server with EAP-Transport Layer Security [TLS] authentication, Kerberos) to identify/authenticate devices on local and/or wide area networks. Organizations determine the required strength of authentication mechanisms by the security categories of information systems. Because of the challenges of applying this control on large scale, organizations are encouraged to only apply the control to those limited number (and type) of devices that truly need to support this capability.

NOTE: The technology does support this requirement, however, third party solutions are required to implement at an infrastructure level.

# macOS Security Compliance Project: Enable Authenticated Root

Authenticated Root _MUST_ be enabled.

When Authenticated Root is enabled the macOS is booted from a signed volume that is cryptographically protected to prevent tampering with the system volume.

NOTE: Authenticated Root is enabled by default on macOS systems.

WARNING: If more than one partition with macOS is detected, the csrutil command will hang awaiting input.

## Check

```
/sbin/mount | /usr/bin/grep ' / ' | /usr/bin/grep -o 'sealed'
```

## Fix

```
/usr/bin/csrutil authenticated-root enable
```

# macOS Security Compliance Project: Enforce Background Security Improvements are Automatically Installed using DDM.

Background Security Improvements _MUST_ be configured to enforce automatic installation and that the user cannot modify the setting within Settings.

## Check

```
/usr/bin/plutil -convert json /var/db/softwareupdate/SoftwareUpdateDDMStatePersistence.plist -o - | /usr/bin/jq --raw-output .'SUCorePersistedStatePolicyFields.SUCoreDDMDeclarationGlobalSettings.enableRapidSecurityResponse'
```

# macOS Security Compliance Project: Disable Blank Blu Ray

Blank Blu Ray media _MUST_ be disabled.

[IMPORTANT]
====
Some organizations rely on the use of removable media for storing and sharing data. Information System Security Officers (ISSOs) may make the risk-based decision not to disable external hard drives to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

[IMPORTANT]
====
Apple has deprecated the use of link:https://github.com/apple/device-management/blob/eb51fb0cb9626cac4717858556912c257a734ce0/mdm/profiles/com.apple.systemuiserver.yaml#L4-L8[media mount controls], using these controls may not work as expected. Third party software may be required to fulfill the compliance requirements.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.systemuiserver')\
.objectForKey('mount-controls'))["blankbd"]
EOS
```

## Configuration profile

```
- PayloadContent:
  - mount-controls:
      blankbd:
      - alert
      - eject
  PayloadType: com.apple.systemuiserver
```

# macOS Security Compliance Project: Disable Blank CD

Blank CD media _MUST_ be disabled.

[IMPORTANT]
====
Some organizations rely on the use of removable media for storing and sharing data. Information System Security Officers (ISSOs) may make the risk-based decision not to disable external hard drives to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

[IMPORTANT]
====
Apple has deprecated the use of link:https://github.com/apple/device-management/blob/eb51fb0cb9626cac4717858556912c257a734ce0/mdm/profiles/com.apple.systemuiserver.yaml#L4-L8[media mount controls], using these controls may not work as expected. Third party software may be required to fulfill the compliance requirements.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.systemuiserver')\
.objectForKey('mount-controls'))["blankcd"]
EOS
```

## Configuration profile

```
- PayloadContent:
  - mount-controls:
      blankcd:
      - alert
      - eject
  PayloadType: com.apple.systemuiserver
```

# macOS Security Compliance Project: Disable Blank DVD

Blank DVD media _MUST_ be disabled.

[IMPORTANT]
====
Some organizations rely on the use of removable media for storing and sharing data. Information System Security Officers (ISSOs) may make the risk-based decision not to disable external hard drives to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

[IMPORTANT]
====
Apple has deprecated the use of link:https://github.com/apple/device-management/blob/eb51fb0cb9626cac4717858556912c257a734ce0/mdm/profiles/com.apple.systemuiserver.yaml#L4-L8[media mount controls], using these controls may not work as expected. Third party software may be required to fulfill the compliance requirements.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.systemuiserver')\
.objectForKey('mount-controls'))["blankdvd"]
EOS
```

## Configuration profile

```
- PayloadContent:
  - mount-controls:
      blankdvd:
      - alert
      - eject
  PayloadType: com.apple.systemuiserver
```

# macOS Security Compliance Project: Bluetooth Status Modification Disabled

The ability to enable or disable Bluetooth _MUST_ be disabled.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowBluetoothModification")) == false && s.objectIsForcedForKey("allowBluetoothModification")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowBluetoothModification: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Enforce Blu Ray Read Only

Blu Ray media _MUST_ be set to read only.

[IMPORTANT]
====
Some organizations rely on the use of removable media for storing and sharing data. Information System Security Officers (ISSOs) may make the risk-based decision not to disable external hard drives to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

[IMPORTANT]
====
Apple has deprecated the use of link:https://github.com/apple/device-management/blob/eb51fb0cb9626cac4717858556912c257a734ce0/mdm/profiles/com.apple.systemuiserver.yaml#L4-L8[media mount controls], using these controls may not work as expected. Third party software may be required to fulfill the compliance requirements.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.systemuiserver')\
.objectForKey('mount-controls'))["bd"]
EOS
```

## Configuration profile

```
- PayloadContent:
  - mount-controls:
      bd:
      - read-only
  PayloadType: com.apple.systemuiserver
```

# macOS Security Compliance Project: Disable Bonjour Multicast

Bonjour multicast advertising _MUST_ be disabled to prevent the system from broadcasting its presence and available services over network interfaces.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.mDNSResponder')\
.objectForKey('NoMulticastAdvertisements').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - NoMulticastAdvertisements: true
  PayloadType: com.apple.mDNSResponder
```

# macOS Security Compliance Project: Disable Burn Support

Burn support _MUST_ be disabled.

[IMPORTANT]
====
Some organizations rely on the use of removable media for storing and sharing data. Information System Security Officers (ISSOs) may make the risk-based decision not to disable external hard drives to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

## Check

```
/usr/bin/profiles -P -o stdout | /usr/bin/grep -Ec '(BurnSupport = off;|ProhibitBurn = 1;)'
```

## Configuration profile

```
- PayloadContent:
  - ProhibitBurn: true
  PayloadType: com.apple.finder
- PayloadContent:
  - BurnSupport: 'off'
  PayloadType: com.apple.DiscRecording
```

# macOS Security Compliance Project: Disable Calendar.app

The macOS built-in Calendar.app _MUST_ be disabled as this application can establish a connection to non-approved services. This rule is in place to prevent inadvertent data transfers.

[IMPORTANT]
====
Some organizations allow the use of the built-in Calendar.app for organizational communication. Information System Security Officers (ISSOs) may make the risk-based decision not to disable the macOS built-in Calendar.app to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

[IMPORTANT]
====
Preventing the launch of any application using the DeniedBinaries key will also prevent the launching of ad-hoc signed binaries and unsigned binaries.
====

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.alr"); var list = ObjC.unwrap(s.objectForKey("DenyList")) || []; (list.some(function(item) { return ObjC.unwrap(item.objectForKey("SigningID")) == "com.apple.iCal"; }) && s.objectIsForcedForKey("DenyList")) ? "PASS" : "FAIL"'
```

# macOS Security Compliance Project: Disable Calendar.app

The macOS built-in Calendar.app _MUST_ be disabled as this application can establish a connection to non-approved services. This rule is in place to prevent inadvertent data transfers.

[IMPORTANT]
====
Some organizations allow the use of the built-in Calendar.app for organizational communication. Information System Security Officers (ISSOs) may make the risk-based decision not to disable the macOS built-in Calendar.app to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

[IMPORTANT]
====
Apple has deprecated the use of link:https://github.com/apple/device-management/blob/eb51fb0cb9626cac4717858556912c257a734ce0/mdm/profiles/com.apple.applicationaccess.new.yaml#L67-L70[application restriction controls], using these controls may not work as expected. Third party software may be required to fulfill the compliance requirements.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
function run() {
  let pref1 = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.applicationaccess.new')\
  .objectForKey('familyControlsEnabled'))
  let pathlist = $.NSUserDefaults.alloc.initWithSuiteName('com.apple.applicationaccess.new')\
  .objectForKey('pathBlackList').js
  for ( let app in pathlist ) {
      if ( ObjC.unwrap(pathlist[app]) == "/Applications/Calendar.app" && pref1 == true ){
          return("true")
      }
  }
  return("false")
  }
EOS
```

## Configuration profile

```
- PayloadContent:
  - familyControlsEnabled: true
  - pathBlackList:
    - /Applications/Calendar.app
  PayloadType: com.apple.applicationaccess.new
```

# macOS Security Compliance Project: Disable Call Recording

The built-in Call Recording _MUST_ be disabled in certain organizations or jurisdictions by legal statutes and/or privacy laws.

The Call Recording service announces to all users that a cellular phone call is about to be recorded. When recording stops (either manually by the user or by ending the call), the recording is saved to a new note in the Notes app. This functionality may be prohibited by certain organizations or jurisdictions by legal statutes and/or privacy laws.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCallRecording")) == false && s.objectIsForcedForKey("allowCallRecording")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCallRecording: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable Camera

It is detrimental for operating systems to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Failing to disconnect from collaborative computing devices (i.e., cameras) can result in subsequent compromises of organizational information. Providing easy methods to physically disconnect from such devices after a collaborative computing session helps to ensure that participants carry out the disconnect activity without having to go through complex and tedious procedures.

This requirement is not applicable to mobile devices (smartphones and tablets), where the use of the camera is a local AO decision.

This requirement is not applicable to dedicated VTC suites located in approved VTC locations that are centrally managed.

For an external camera, if there is not a method for the operator to manually disconnect camera at the end of collaborative computing sessions, this is a finding.

For a built-in camera, the camera must be protected by a camera cover (e.g., laptop camera cover slide) when not in use. If the built-in camera is not protected with a camera cover, or is not physically disabled, this is a finding.

If the camera is not disconnected, covered, or physically disabled, the following configuration is required.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowCamera")) == false && s.objectIsForcedForKey("allowCamera")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowCamera: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Enforce CD Read Only

CD media _MUST_ be set to read only.

[IMPORTANT]
====
Some organizations rely on the use of removable media for storing and sharing data. Information System Security Officers (ISSOs) may make the risk-based decision not to disable external hard drives to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

[IMPORTANT]
====
Apple has deprecated the use of link:https://github.com/apple/device-management/blob/eb51fb0cb9626cac4717858556912c257a734ce0/mdm/profiles/com.apple.systemuiserver.yaml#L4-L8[media mount controls], using these controls may not work as expected. Third party software may be required to fulfill the compliance requirements.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.systemuiserver')\
.objectForKey('mount-controls'))["cd"]
EOS
```

## Configuration profile

```
- PayloadContent:
  - mount-controls:
      cd:
      - read-only
  PayloadType: com.apple.systemuiserver
```

# macOS Security Compliance Project: Issue or Obtain Public Key Certificates from an Approved Service Provider

The organization _MUST_ issue or obtain public key certificates from an organization-approved service provider and ensure only approved trust anchors are in the System Keychain.

## Check

```
/usr/bin/security dump-keychain /Library/Keychains/System.keychain | /usr/bin/awk -F'"' '/labl/ {print $4}'
```

# macOS Security Compliance Project: Allow Administrators to Modify Security Settings and System Attributes

The information system _IS_ configured to allow administrators to modify security settings and system attributes.

The macOS is a UNIX 03-compliant operating system, which allows administrators of the system to change security settings and system attributes, including those which are kept within preference panes that are locked for standard users. .

link:https://support.apple.com/guide/mac-help/change-permissions-for-files-folders-or-disks-mchlp1203/mac[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Enforce Installation of XProtect Remediator and Gatekeeper Updates Automatically

Software Update _MUST_ be configured to update XProtect Remediator and Gatekeeper automatically.

This setting enforces definition updates for XProtect Remediator and Gatekeeper; with this setting in place, new malware and adware that Apple has added to the list of malware or untrusted software will not execute. These updates do not require the computer to be restarted.

link:https://support.apple.com/en-us/HT207005[]

NOTE: Software update will automatically update XProtect Remediator and Gatekeeper by default in the macOS.

NOTE: This may no longer be a valid setting in macOS 27.0 and higher, as Apple has removed the ability to disable automatic updates for XProtect Remediator and Gatekeeper.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.SoftwareUpdate')\
.objectForKey('ConfigDataInstall').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - ConfigDataInstall: true
  PayloadType: com.apple.SoftwareUpdate
```

# macOS Security Compliance Project: Configure Automated Flaw Remediation

The macOS system _MUST_ be configured to determine the state of system components with regard to flaw remediation.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Protect Audit Integrity with Cryptographic Mechanisms

The information system _IS_ configured to implement cryptographic mechanisms to protect the integrity of audit information and audit tools.

The Apple Secure Enclave includes a dedicated Advanced Encryption Standard (AES) crypto engine built into the direct memory access (DMA) path between the flash storage and main system memory, which powers line-speed encrypted storage with FileVault and makes internal volume highly efficient.

link:https://support.apple.com/guide/security/the-secure-enclave-sec59b0b31ff/web[]

NOTE: This will only apply to a Mac that includes a Secure Enclave security chip.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Disable Definition Lookup on the Device

The iOS device _MUST_ be configured not use the spell check feature of the OS.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowDefinitionLookup")) == false && s.objectIsForcedForKey("allowDefinitionLookup")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowDefinitionLookup: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable Dictation

Dictation _MUST_ be disabled on Intel based Macs as the feature On Device Dictation is only available on Apple Silicon devices. When enabled on Apple Silicon Macs, on device dictation _MUST_ be enabled as well to prevent data from being sent off device.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.ironwood.support"); (ObjC.unwrap(s.objectForKey("Ironwood Allowed")) == false && s.objectIsForcedForKey("Ironwood Allowed")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowDictation: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Integrate System into a Directory Services Infrastructure

The macOS system _MUST_ be integrated into a directory services infrastructure.

A directory service infrastructure enables centralized user and rights management, as well as centralized control over computer and user configurations. Integrating the macOS systems used throughout an organization into a directory services infrastructure ensures more administrator oversight and security than allowing distinct user account databases to exist on each separate system.

## Check

```
/usr/bin/dscl localhost -list . | /usr/bin/grep -qvE '(Contact|Search|Local|^$)'; /bin/echo $?
```

# macOS Security Compliance Project: Disable Disk Images

Disk images _MUST_ be disabled.

[IMPORTANT]
====
Some organizations rely on the use of removable media for storing and sharing data. Information System Security Officers (ISSOs) may make the risk-based decision not to disable external hard drives to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

[IMPORTANT]
====
Apple has deprecated the use of link:https://github.com/apple/device-management/blob/eb51fb0cb9626cac4717858556912c257a734ce0/mdm/profiles/com.apple.systemuiserver.yaml#L4-L8[media mount controls], using these controls may not work as expected. Third party software may be required to fulfill the compliance requirements.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.systemuiserver')\
.objectForKey('mount-controls'))["disk-image"]
EOS
```

## Configuration profile

```
- PayloadContent:
  - mount-controls:
      disk-image:
      - alert
      - eject
  PayloadType: com.apple.systemuiserver
```

# macOS Security Compliance Project: Disable DVD-RAM

DVD-RAM media _MUST_ be disabled.

[IMPORTANT]
====
Some organizations rely on the use of removable media for storing and sharing data. Information System Security Officers (ISSOs) may make the risk-based decision not to disable external hard drives to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

[IMPORTANT]
====
Apple has deprecated the use of link:https://github.com/apple/device-management/blob/eb51fb0cb9626cac4717858556912c257a734ce0/mdm/profiles/com.apple.systemuiserver.yaml#L4-L8[media mount controls], using these controls may not work as expected. Third party software may be required to fulfill the compliance requirements.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.systemuiserver')\
.objectForKey('mount-controls'))["dvdram"]
EOS
```

## Configuration profile

```
- PayloadContent:
  - mount-controls:
      dvdram:
      - alert
      - eject
  PayloadType: com.apple.systemuiserver
```

# macOS Security Compliance Project: Enforce Access Restrictions

The information system _IS_ configured to enforce access restrictions and support auditing of the enforcement actions.

The inherent configuration of a macOS provides users with the ability to set their own permission settings to control who can view and alter files on the computer.

link:https://support.apple.com/guide/mac-help/change-permissions-for-files-folders-or-disks-mchlp1203/mac[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Ensure Allow Erase All Content and Settings is set to Disabled

Erase all contents and settings _MUST_ be disabled on institutionally owned devices.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowEraseContentAndSettings")) == false && s.objectIsForcedForKey("allowEraseContentAndSettings")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowEraseContentAndSettings: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Generate Error Messages without Exploitable Information

The information system _IS_ configured to generate error messages that provide the information necessary for corrective actions without revealing information that could be exploited by adversaries.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Ensure All APFS and HFS+ External User Storage Volumes Are Encrypted

All APFS and HFS+ external user storage volumes _MUST_ be encrypted.

While FileVault protects the boot volume, data may be copied to attached external storage and reduce the protection afforded by FileVault. All external user data volumes (APFS or HFS+) _MUST_ be encrypted to protect user data from loss or tampering. CoreStorage has been deprecated and replaced with APFS for volume encryption.

## Check

```
( for id in $(/usr/sbin/diskutil list external | /usr/bin/grep -oE 'disk[0-9]+(s[0-9]+)*' | /usr/bin/sort -u); do /usr/sbin/diskutil info "$id" 2>/dev/null | /usr/bin/awk -v id="$id" '{k=$0; sub(/:.*/,"",k); gsub(/^[ \t]+|[ \t]+$/,"",k); v=$0; sub(/^[^:]*:[ \t]*/,"",v)} k=="Volume Name"{n=v} k=="Type (Bundle)"{t=v} k=="Mount Point"{m=v} k=="Protocol"{p=v} k=="FileVault"{f=v} k=="LV UUID"{cs=1} END{if((t!="apfs"&&t!="hfs")||m~/CoreSimulator/||p=="Disk Image")exit; if(t=="hfs"&&!cs)f="No"; if(f~/^Yes/)exit; nm=(n!=""?n:id); print (f~/^No/)?nm:nm " (unknown)"}'; done | /usr/bin/awk 'length($0){u=u (u?", ":"") $0} END{print (u?"Unencrypted external volumes: " u:"Yes")}' )
```

# macOS Security Compliance Project: Access to External Storage Must Be Defined

Access to external storage _MUST_ be managed.

NOTE: Apple's built in method using declarative device management method only allows you to set external storage management to Allowed, ReadOnly, and Disallowed.

## Check

```
/usr/bin/plutil -convert json /var/db/ManagedConfigurationFiles/DiskManagement/DiskManagement_Settings.plist -o - | /usr/bin/jq --raw-output '.Restrictions.ExternalStorage'
```

# macOS Security Compliance Project: Disable FaceTime.app

The macOS built-in FaceTime.app _MUST_ be disabled, unless FaceTime is an approved collaboration tool.

The FaceTime.app establishes a connection to Apple's iCloud service, even when security controls have been put in place to disable iCloud access.

[IMPORTANT]
====
Preventing the launch of any application using the DeniedBinaries key will also prevent the launching of ad-hoc signed binaries and unsigned binaries.
====

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.alr"); var list = ObjC.unwrap(s.objectForKey("DenyList")) || []; (list.some(function(item) { return ObjC.unwrap(item.objectForKey("SigningID")) == "com.apple.FaceTime"; }) && s.objectIsForcedForKey("DenyList")) ? "PASS" : "FAIL"'
```

# macOS Security Compliance Project: Disable FaceTime.app

The macOS built-in FaceTime.app _MUST_ be disabled, unless FaceTime is an approved collaboration tool.

The FaceTime.app establishes a connection to Apple's iCloud service, even when security controls have been put in place to disable iCloud access.

[IMPORTANT]
====
Apple has deprecated the use of link:https://github.com/apple/device-management/blob/eb51fb0cb9626cac4717858556912c257a734ce0/mdm/profiles/com.apple.applicationaccess.new.yaml#L67-L70[application restriction controls], using these controls may not work as expected. Third party software may be required to fulfill the compliance requirements.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
function run() {
  let pref1 = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.applicationaccess.new')\
  .objectForKey('familyControlsEnabled'))
  let pathlist = $.NSUserDefaults.alloc.initWithSuiteName('com.apple.applicationaccess.new')\
  .objectForKey('pathBlackList').js
  for ( let app in pathlist ) {
      if ( ObjC.unwrap(pathlist[app]) == "/Applications/FaceTime.app" && pref1 == true ){
          return("true")
      }
  }
  return("false")
  }
EOS
```

## Configuration profile

```
- PayloadContent:
  - familyControlsEnabled: true
  - pathBlackList:
    - /Applications/FaceTime.app
  PayloadType: com.apple.applicationaccess.new
```

# macOS Security Compliance Project: Configure System to Fail to a Known Safe State if System Initialization, Shutdown, or Abort Fails

The information system _IS_ configured to fail to a known safe state in the event of a failed system initialization, shutdown, or abort.

Failure to a known safe state helps prevent systems from failing to a state that may cause loss of data or unauthorized access to system resources.

Apple File System (APFS) is the default file system for Mac computers using macOS 10.13 and all later versions. APFS includes native encryption, safe document saves, stable snapshots, and crash protection; these features ensure that the macOS fails to safe state.

link:https://developer.apple.com/videos/play/wwdc2017/715/[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: FileVault Authorized Users

macOS _MUST_ be configured to only allow authorized users to unlock FileVault upon startup.

## Check

```
/usr/bin/fdesetup list | /usr/bin/awk -F',' '{print $1}'
```

## Fix

```
/usr/bin/fdesetup remove -user NOT_AUTHORIZED_USERNAME
```

# macOS Security Compliance Project: Disable FileVault Automatic Login

If FileVault is enabled, automatic login _MUST_ be disabled, so that both FileVault and login window authentication are required.

The default behavior of macOS when FileVault is enabled is to automatically log in to the computer once successfully passing your FileVault credentials.

NOTE: DisableFDEAutoLogin does not have to be set on Apple Silicon based macOS systems that are smartcard enforced as smartcards are available at pre-boot.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.loginwindow')\
.objectForKey('DisableFDEAutoLogin').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - DisableFDEAutoLogin: true
  PayloadType: com.apple.loginwindow
```

# macOS Security Compliance Project: Control Connections to Other Systems via a Deny-All and Allow-by-Exception Firewall Policy

A deny-all and allow-by-exception firewall policy _MUST_ be employed for managing connections to other systems.

Organizations _MUST_ ensure the built-in packet filter firewall is configured correctly to employ the default deny rule.

Failure to restrict network connectivity to authorized systems permits inbound connections from malicious systems. It also permits outbound connections that may facilitate the exfiltration of data.

If you are using a third-party firewall solution, this setting does not apply.

[IMPORTANT]
====
Configuring the built-in packet filter firewall to employ the default deny rule has the potential to interfere with applications on the system in an unpredictable manner. Information System Security Officers (ISSOs) may make the risk-based decision not to configure the built-in packet filter firewall to employ the default deny rule to avoid losing functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

## Check

```
/sbin/pfctl -a '*' -sr 2> /dev/null | /usr/bin/grep -c "block drop in all"
```

# macOS Security Compliance Project: Enable Firewall Logging

Firewall logging _MUST_ be enabled.

Firewall logging ensures that malicious network activity will be logged to the system.

NOTE: The firewall data is logged to Apple's Unified Logging with the subsystem `com.apple.alf` and the data is marked as private. In order to enable private data, review the `com.apple.alf.private_data.mobileconfig` file in the project's `includes` folder.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
function run() {
  let pref1 = $.NSUserDefaults.alloc.initWithSuiteName('com.apple.security.firewall')\
  .objectForKey('EnableLogging').js
  let pref2 = $.NSUserDefaults.alloc.initWithSuiteName('com.apple.security.firewall')\
  .objectForKey('LoggingOption').js
  if ( pref1 == true && pref2 == "detail" ){
    return("true")
  } else {
    return("false")
  }
}
EOS
```

## Configuration profile

```
- PayloadContent:
  - EnableLogging: true
  - LoggingOption: detail
  PayloadType: com.apple.security.firewall
```

# macOS Security Compliance Project: Enable Firmware Password

A firmware password _MUST_ be enabled and set.

Single user mode, recovery mode, the Startup Manager, and several other tools are available on macOS by holding the "Option" key down during startup. Setting a firmware password restricts access to these tools.

To set a firmware passcode use the following command:

[source,bash]
----
/usr/sbin/firmwarepasswd -setpasswd
----

NOTE: If firmware password or passcode is forgotten, the only way to reset the forgotten password is through the use of a machine specific binary generated and provided by Apple. Schedule a support call, and provide proof of purchase before the firmware binary will be generated.

NOTE: Firmware passwords are not supported on Apple Silicon devices. This rule is only applicable to Intel devices.

## Check

```
/usr/sbin/firmwarepasswd -check | /usr/bin/grep -c "Password Enabled: Yes"
```

# macOS Security Compliance Project: Enable Gatekeeper

Gatekeeper _MUST_ be enabled.

Gatekeeper is a security feature that ensures that applications are digitally signed by an Apple-issued certificate before they are permitted to run. Digital signatures allow the macOS host to verify that the application has not been modified by a malicious third party.

Administrator users will still have the option to override these settings on a case-by-case basis.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.systempolicy.control"); (ObjC.unwrap(s.objectForKey("EnableAssessment")) == true && s.objectIsForcedForKey("EnableAssessment")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - EnableAssessment: true
  PayloadType: com.apple.systempolicy.control
```

# macOS Security Compliance Project: Enforce Gatekeeper 30 Day Automatic Rearm

Gatekeeper _MUST_ be configured to automatically rearm after 30 days if disabled.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.security')\
.objectForKey('GKAutoRearm').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - com.apple.security:
      GKAutoRearm: true
  PayloadType: com.apple.ManagedClient.preferences
```

# macOS Security Compliance Project: Disable Genmoji AI Creation

Apple Intelligence features such as Genmoji that use off device AI _MUST_ be disabled.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowGenmoji")) == false && s.objectIsForcedForKey("allowGenmoji")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowGenmoji: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Allow Administrators to Promote Other Users to Administrator Status

The information system _IS_ configured to allow current administrators to promote standard users to administrator user status.

The macOS is a UNIX 03-compliant operating system which allows administrators of the system to grant privileges to other users.

link:https://support.apple.com/guide/mac-help/set-up-other-users-on-your-mac-mtusr001/mac[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Remove Guest Folder if Present

The guest folder _MUST_ be deleted if present.

## Check

```
/bin/ls /Users/ | /usr/bin/grep -c "Guest"
```

## Fix

```
/bin/rm -Rf /Users/Guest
```

# macOS Security Compliance Project: Disable Handoff

Handoff _MUST_ be disabled.

Handoff allows you to continue working on a document or project when the user switches from one Apple device to another. Disabling Handoff prevents data transfers to unauthorized devices.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowActivityContinuation")) == false && s.objectIsForcedForKey("allowActivityContinuation")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowActivityContinuation: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Enable DestroyFVKeyOnStandby on Hibernate

DestroyFVKeyOnStandby on hibernate _MUST_ be enabled.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.MCX')\
.objectForKey('DestroyFVKeyOnStandby').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - DestroyFVKeyOnStandby: true
  PayloadType: com.apple.MCX
```

# macOS Security Compliance Project: Enable Hibernate Mode (Intel)

Hibernate mode _MUST_ be enabled.

This will store a copy of memory to persistent storage, and will remove power to memory. This setting will stop the potential for a cold-boot attack.

## Check

```
error_count=0
if /usr/sbin/ioreg -rd1 -c IOPlatformExpertDevice 2>&1 | /usr/bin/grep -qEi "MacBook|Mac[0-9]"; then
  hibernateMode=$(/usr/bin/pmset -b -g | /usr/bin/grep hibernatemode 2>&1 | /usr/bin/awk '{print $2}')
  hibernateStandbyLowValue=$(/usr/bin/pmset -g | /usr/bin/grep standbydelaylow 2>&1 | /usr/bin/awk '{print $2}')
  hibernateStandbyHighValue=$(/usr/bin/pmset -g | /usr/bin/grep standbydelayhigh 2>&1 | /usr/bin/awk '{print $2}')
  hibernateStandbyThreshValue=$(/usr/bin/pmset -g | /usr/bin/grep highstandbythreshold 2>&1 | /usr/bin/awk '{print $2}')

  if [[ "$hibernateStandbyLowValue" == "" ]] || [[ "$hibernateStandbyLowValue" -gt 900 ]]; then
    ((error_count++))
  fi
  if [[ "$hibernateStandbyHighValue" == "" ]] || [[ "$hibernateStandbyHighValue" -gt 900 ]]; then
    ((error_count++))
  fi
  if [[ "$hibernateStandbyThreshValue" == "" ]] || [[ "$hibernateStandbyThreshValue" -lt 90 ]]; then
    ((error_count++))
  fi
  if [[ "$hibernateMode" == "" ]] || [[ "$hibernateMode" != 25 ]]; then
    ((error_count++))
  fi
fi
echo "$error_count"
```

## Fix

```
/usr/bin/pmset -a standbydelaylow 900
/usr/bin/pmset -a standbydelayhigh 900
/usr/bin/pmset -a highstandbythreshold 90
/usr/bin/pmset -a hibernatemode 25
```

# macOS Security Compliance Project: Configure User's Home Folders to Apple's Default

The system _MUST_ be configured to prevent access to other user's home folders.

Configuring the operating system to use the most restrictive permissions possible for user home directories helps to protect against inadvertent disclosures.

## Check

```
Verify the macOS system is configured so that permissions are set correctly on user home directories with the following commands:
/bin/ls -le /Users

This command will return a listing of the permissions of the root of every user account configured on the system. For each of the users, the permissions must be "drwxr-xr-x+", with the user listed as the owner and the group listed as \"staff\". The plus(+) sign indicates an associated Access Control List, which must be:
0: group:everyone deny delete

For every authorized user account, also run the following command:
/usr/bin/sudo /bin/ls -le /Users/userid, where userid is an existing user.

This command will return the permissions of all the objects under the users' home directory. The permissions for each of the subdirectories must be:
drwx------+
0: group:everyone deny delete

The exception is the \"Public\" directory, whose permissions must match the following:

drwxr-xr-x+
0: group:everyone deny delete

If the permissions returned by either of these checks differ from what is shown, this is a finding.
```

# macOS Security Compliance Project: Secure User's Home Folders

The system _MUST_ be configured to prevent access to other user's home folders.

The default behavior of macOS is to allow all valid users access to the top level of every other user's home folder while restricting access only to the Apple default folders within.

## Check

```
/usr/bin/find /System/Volumes/Data/Users -mindepth 1 -maxdepth 1 -type d ! \( -perm 700 -o -perm 711 \) | /usr/bin/grep -v "Shared" | /usr/bin/grep -v "Guest" | /usr/bin/wc -l | /usr/bin/xargs
```

## Fix

```
IFS=$'\n'
for userDirs in $( /usr/bin/find /System/Volumes/Data/Users -mindepth 1 -maxdepth 1 -type d ! \( -perm 700 -o -perm 711 \) | /usr/bin/grep -v "Shared" | /usr/bin/grep -v "Guest" ); do
  /bin/chmod og-rwx "$userDirs"
done
unset IFS
```

# macOS Security Compliance Project: Disable the Built-in Web Server

The built-in web server which is managed by launchd is a non-essential service built into macOS and _MUST_ be disabled and not running.

NOTE: The built in web server service is disabled at startup by default macOS.

## Check

```
result="FAIL"
enabled=$(/bin/launchctl print-disabled system | /usr/bin/grep '"org.apache.httpd" => enabled')
running=$(/bin/launchctl print system/org.apache.httpd 2>/dev/null)

if [[ -z "$running" ]] && [[ -z "$enabled" ]]; then
  result="PASS"
elif [[ -n "$running" ]]; then
  result="${result}  RUNNING"
elif [[ -n "$enabled" ]]; then
  result="${result}  ENABLED"
fi
echo $result
```

## Fix

```
/usr/sbin/apachectl stop 2>/dev/null
/bin/launchctl disable system/org.apache.httpd
```

# macOS Security Compliance Project: Disable iCloud Storage Setup during Setup Assistant

The prompt to set up iCloud storage services during Setup Assistant _MUST_ be disabled.

The default behavior of macOS is to prompt new users to set up storage in iCloud. Disabling the iCloud storage setup prompt provides organizations more control over the storage of their data.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.SetupAssistant.managed"); (ObjC.unwrap(s.objectForKey("SkipSetupItems").containsObject("iCloudStorage")) == true && s.objectIsForcedForKey("SkipSetupItems")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - SkipSetupItems:
    - iCloudStorage
  PayloadType: com.apple.SetupAssistant.managed
```

# macOS Security Compliance Project: Configure the System to Uniquely Identify and Authenticate Non-Organizational Users

The information system uniquely identifies and authenticates non-organizational users (or processes acting on behalf of non-organizational users).

NOTE: This requirement is NA for this technology.

# macOS Security Compliance Project: Disable Apple Intelligence Image Playground

Apple Intelligence features such as Image Playground _MUST_ be disabled due to the fact they use off device AI.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowImagePlayground")) == false && s.objectIsForcedForKey("allowImagePlayground")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowImagePlayground: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Configure the System to Implement Approved Cryptography to Protect Information

The information system _IS_ configured to implement approved cryptography to protect information.

Use of weak or untested encryption algorithms undermines the purposes of utilizing encryption to protect data. The operating system must implement cryptographic modules that adhere to the higher standards that have been tested, validated, and approved by the federal government.

Apple is committed to the FIPS validation process and historically has always submitted and validated the cryptographic modules in macOS.

link:https://csrc.nist.gov/Projects/cryptographic-module-validation-program/validated-modules[]

link:https://support.apple.com/en-us/HT201159[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement using FIPS Validated Cryptographic Modules.

# macOS Security Compliance Project: Configure the System to Protect Memory from Unauthorized Code Execution

The information system _IS_ configured to implement non-executable data to protect memory from code execution.

Some adversaries launch attacks with the intent of executing code in non-executable regions of memory or in memory locations that are prohibited (e.g., buffer overflow attacks). Security safeguards (e.g., data execution prevention and address space layout randomization) can be employed to protect non-executable regions of memory. Data execution prevention safeguards can either be hardware-enforced or software-enforced; hardware-enforced methods provide the greater strength of mechanism.

macOS supports address space layout randomization (ASLR), position-independent executable (PIE), Stack Canaries, and NX stack and heap protection.

link:https://developer.apple.com/library/archive/documentation/Darwin/Conceptual/64bitPorting/transition/transition.html[]

link:https://developer.apple.com/library/archive/qa/qa1788/_index.html[]

link:https://www.apple.com/macos/security/[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Information Input Validation

Check the validity of the following information inputs: organization-defined information inputs to the systems.

Checking the valid syntax and semantics of system inputs—including character set, length, numerical range, and acceptable values—verifies that inputs match specified definitions for format and content. For example, if the organization specifies that numerical values between 1-100 are the only acceptable inputs for a field in a given application, inputs of "387," "abc," or "%K%" are invalid inputs and are not accepted as input to the system. Valid inputs are likely to vary from field to field within a software application. Applications typically follow well-defined protocols that use structured messages (i.e., commands or queries) to communicate between software modules or system components. Structured messages can contain raw or unstructured data interspersed with metadata or control information. If software applications use attacker-supplied inputs to construct structured messages without properly encoding such messages, then the attacker could insert malicious commands or special characters that can cause the data to be interpreted as control information or metadata. Consequently, the module or component that receives the corrupted output will perform the wrong operations or otherwise interpret the data incorrectly. Prescreening inputs prior to passing them to interpreters prevents the content from being unintentionally interpreted as commands. Input validation ensures accurate and correct inputs and prevents attacks such as cross-site scripting and a variety of injection attacks.

NOTE: This requirement is NA for this technology.

# macOS Security Compliance Project: Ensure Allow Installing Configuration Profiles is Set to Disabled

Configuration profiles _MUST_ be installed via an organization's MDM.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowUIConfigurationProfileInstallation")) == false && s.objectIsForcedForKey("allowUIConfigurationProfileInstallation")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowUIConfigurationProfileInstallation: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Configure Install.log Retention to $ODV

The install.log _MUST_ be configured to require records be kept for a organizational defined value before deletion, unless the system uses a central audit record storage facility.

## Check

```
/usr/sbin/aslmanager -dd 2>&1 | /usr/bin/awk '/\/var\/log\/install.log$/ {count++} /Processing module com.apple.install/,/Finished/ { for (i=1;i<=NR;i++) { if ($i == "TTL" && $(i+2) >= $ODV) { ttl="True" }; if ($i == "MAX") {max="True"}}} END{if (count > 1) { print "Multiple config files for /var/log/install, manually remove the extra files"} else if (max == "True") { print "all_max setting is configured, must be removed" } if (ttl != "True") { print "TTL not configured" } else { print "Yes" }}'
```

## Fix

```
/usr/bin/sed -i '' "s/\* file \/var\/log\/install.log.*/\* file \/var\/log\/install.log format='\$\(\(Time\)\(JZ\)\) \$Host \$\(Sender\)\[\$\(PID\\)\]: \$Message' rotate=utc compress file_max=50M size_only ttl=$ODV/g" /etc/asl/com.apple.install
```

# macOS Security Compliance Project: Ensure All Internal User Storage APFS Volumes Are Encrypted

All internal user storage APFS volumes _MUST_ be encrypted.

While FileVault protects the boot volume, data may be copied to other attached internal storage and reduce the protection afforded by FileVault. All internal APFS volumes that carry user data and do not have a specific role (Preboot, Recovery, VM) _MUST_ be encrypted to protect user data from loss or tampering.

## Check

```
fail=$(/usr/sbin/diskutil list internal | /usr/bin/grep "APFS Volume" | /usr/bin/awk '{print $NF}' | /usr/bin/xargs -n1 /usr/sbin/diskutil info 2>/dev/null | /usr/bin/awk '
  /Volume Name:/{name=$0; sub(/^[ \t]*Volume Name:[ \t]*/,"",name)}
  /FileVault:/{
    if ($2=="No" && name !~ /^(Preboot|Recovery|VM)$/) {
      if (list=="") list=name; else list=list ", " name
    }
  }
  END{print list}')
if [ -z "$fail" ]; then
  /bin/echo "Yes"
else
  /bin/echo "Unencrypted internal user APFS volumes: $fail"
fi
```

# macOS Security Compliance Project: Disable iPhone Mirroring

iPhone Mirroring _MUST_ be disabled to prevent file transfers to or from unauthorized devices. On macOS, disabling iPhone Mirroring prevents potentially unauthorized applications from appearing as if they are installed on the device.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowiPhoneMirroring")) == false && s.objectIsForcedForKey("allowiPhoneMirroring")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowiPhoneMirroring: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable Infrared (IR) support

Infrared (IR) support _MUST_ be disabled to prevent users from controlling the system with IR devices.

By default, if IR is enabled, the system will accept IR control from any remote device.

NOTE: This is applicable only to models of Mac Mini systems earlier than Mac Mini8,1.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.driver.AppleIRController')\
.objectForKey('DeviceEnabled').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - com.apple.driver.AppleIRController:
      DeviceEnabled: false
  PayloadType: com.apple.ManagedClient.preferences
```

# macOS Security Compliance Project: Configure the System to Separate User and System Functionality

The information system _IS_ configured to isolate security functions from non-security functions.

link:https://support.apple.com/guide/security/welcome/web[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Enable Library Validation

Library validation  _MUST_ be enabled.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.security.libraryvalidation')\
.objectForKey('DisableLibraryValidation').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - DisableLibraryValidation: false
  PayloadType: com.apple.security.libraryvalidation
```

# macOS Security Compliance Project: Only allow authorized users to select auditable events

Without the capability to restrict which roles and individuals can select which events are audited, unauthorized personnel may be able to prevent the auditing of critical events. Misconfigured audits may degrade the system's performance by overwhelming the audit log. Misconfigured audits may also make it more difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Limit Impact of Denial of Service Attacks

The macOS should be configured to limit the impact of Denial of Service (DoS) attacks.

DoS attacks leave authorized users unable to access information systems, devices, or other network resources due to the actions of a malicious cyber threat actor. When this occurs, the organization must operate at degraded capacity; often resulting in an inability to accomplish its mission.

To limit the impact of DoS attacks, organizations may choose to employ increased capacity and service redundancy, which has the potential to reduce systems' susceptibility to some DoS attacks. Managing excess capacity may include, for example, establishing selected usage priorities, quotas, or partitioning. Many operating systems can be integrated with enterprise-level firewalls and networking equipment that meet or exceed this requirement.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Limit Concurrent GUI Sessions to 10 for all Accounts

The information system _IS_ configured to limit the number of concurrent graphical user interface (GUI) sessions to a maximum of ten for all users.

Operating system management includes the ability to control the number of users and user sessions that utilize an operating system. Limiting the number of allowed users and sessions per user helps reduce the risks related to Denial-of-Service (DoS) attacks. This requirement addresses concurrent sessions for information system accounts and does not address concurrent sessions by single users via multiple system accounts. The maximum number of concurrent sessions should be defined based upon mission needs and the operational environment for each system.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Enforce Approved Authorization for Logical Access

The information system _IS_ configured to enforce an approved authorization process before granting users logical access.

The inherent configuration of the macOS does not grant users logical access without authorization. Authorization is achieved on the macOS through permissions, which are controlled at many levels, from the Mach and BSD components of the kernel, through higher levels of the operating system and, for networked applications, through the networking protocols. Permissions can be granted at the level of directories, subdirectories, files or applications, or specific data within files or functions within applications.

link:https://developer.apple.com/library/archive/documentation/Security/Conceptual/AuthenticationAndAuthorizationGuide/Permissions/Permissions.html[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Prevent AdminHostInfo from Being Available at Login Window

The system _MUST_ be configured to not display sensitive information at the login window. If the key `AdminHostInfo` is configured with a string value, it will allow the HostName, IP Address, and operating system version and build to be displayed when clicking on the clock area of the login window.

Configuring this key to be an integer value, since it expects a string value, will effectively disable the behavior.

NOTE: This configuration requires it to be deployed via Managed Preferences rather than directly to com.apple.loginwindow.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.loginwindow')\
.integerForKey('AdminHostInfo')
EOS
```

## Configuration profile

```
- PayloadContent:
  - com.apple.loginwindow:
      AdminHostInfo: -1
  PayloadType: com.apple.ManagedClient.preferences
```

# macOS Security Compliance Project: Prevent AdminHostInfo from Being Available at LoginWindow

The system _MUST_ be configured to not display sensitive information at the LoginWindow. The key AdminHostInfo when configured will allow the HostName, IP Address, and operating system version and build to be displayed.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.loginwindow')\
.objectIsForcedForKey('AdminHostInfo')
EOS
```

# macOS Security Compliance Project: Display logoff capability and message to prevent exploitation

Provides a logout capability for user-initiated communications sessions whenever authentication is used to gain access to the system.

Displays an explicit logout message to users indicating the reliable termination of authenticated communications sessions.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Disable Mail App

The macOS built-in Mail.app _MUST_ be disabled, unless Mail is an approved emailtool.

[IMPORTANT]
====
Some organizations allow the use of the built-in Mail.app for organizational communication. Information System Security Officers (ISSOs) may make the risk-based decision not to disable the macOS built-in Mail.app to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

[IMPORTANT]
====
Apple has deprecated the use of link:https://github.com/apple/device-management/blob/eb51fb0cb9626cac4717858556912c257a734ce0/mdm/profiles/com.apple.applicationaccess.new.yaml#L67-L70[application restriction controls], using these controls may not work as expected. Third party software may be required to fulfill the compliance requirements.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
function run() {
  let pref1 = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.applicationaccess.new')\
  .objectForKey('familyControlsEnabled'))
  let pathlist = $.NSUserDefaults.alloc.initWithSuiteName('com.apple.applicationaccess.new')\
  .objectForKey('pathBlackList').js
  for ( let app in pathlist ) {
      if ( ObjC.unwrap(pathlist[app]) == "/Applications/Mail.app" && pref1 == true ){
          return("true")
      }
  }
  return("false")
  }
EOS
```

## Configuration profile

```
- PayloadContent:
  - familyControlsEnabled: true
  - pathBlackList:
    - /Applications/Mail.app
  PayloadType: com.apple.applicationaccess.new
```

# macOS Security Compliance Project: Disable Apple Intelligence Mail Smart Replies

Apple Intelligence features such as Mail Smart Replies that use off device AI _MUST_ be disabled.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowMailSmartReplies")) == false && s.objectIsForcedForKey("allowMailSmartReplies")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowMailSmartReplies: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable Apple Intelligence Mail Summary

Apple Intelligence features such as Apple Mail Summary that use off device AI _MUST_ be disabled.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowMailSummary")) == false && s.objectIsForcedForKey("allowMailSummary")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowMailSummary: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Ensure the System Implements Malicious Code Protection Mechanisms

The inherent configuration of the macOS _IS_ in compliance as Apple has designed the system with three layers of protection against malware. Each layer of protection is comprised of one or more malicious code protection mechanisms, which are automatically implemented and which, collectively, meet the requirements of all applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance for malicious code prevention.

1. This  first layer of defense targets the distribution of malware; the aim is to prevent malware from ever launching.
The following mechanisms are inherent to the macOS design and constitute the first layer of protection against malicious code:
*	The Apple App Store: the safest way to add new applications to a Mac is by downloading them from the App Store; all apps available for download from the App Store have been reviewed for signs of tampering and signed by Apple to indicate that the app meets security requirements and does not contain malware.
*	XProtect: a built-in, signature-based, anti-virus, anti-malware technology inherent to all Macs. XProtect automatically detects and blocks the execution of known malware.
  *	In macOS 10.15 and all subsequent releases, XProtect checks for known malicious content when:
    *	an app is first launched,
    *	an app has been changed (in the file system), and
    *	XProtect signatures are updated.
*	YARA: another built-in tool (inherent to all Macs), which conducts signature-based detection of malware. Apple updates YARA rules regularly.
*	Gatekeeper: a security feature inherent to all Macs; Gatekeeper scans apps to detect malware and/or revocations of a developer's signing certificate and prevents unsafe apps from running.
*	Notarization: Apple performs regular, automated scans to detect signs of malicious content and to verify developer ID-signed software; when no issues are found, Apple notarizes the software and delivers the results of scans to the system owner.

2. The second layer of defense targets malware that manages to appear on a Mac before it runs; the aim is to quickly identify and block any malware present on a Mac in order to prevent the malware from running and further spreading.
The following mechanisms are inherent to the macOS design and constitute the second layer of protection against malicious code:
*	XProtect (defined above).
*	Gatekeeper (defined above).
*	Notarization (defined above).

3.  The third layer of defense targets infected Mac system(s); the aim is to remediate Macs on which malware has managed to successfully execute.
The following mechanism is inherent to the macOS design and constitutes the third layer of protection against malicious code:
*	Apple's XProtect: a technology included on all macOS systems. XProtect will remediate infections upon receiving updated information delivered and when infections are detected

link:https://support.apple.com/guide/security/protecting-against-malware-sec469d47bd8/1/web/1[]

link:https://support.apple.com/guide/security/app-security-overview-sec35dd877d0/web[]

# macOS Security Compliance Project: Managed Access Control Points

Route remote accesses through authorized and managed network access control points.

Organizations consider the Trusted Internet Connections (TIC) initiative requirements for external network connections since limiting the number of access control points for remote access reduces attack surfaces.

NOTE: This requirement is NA for this technology.

# macOS Security Compliance Project: Map identity for PKI based authentication

Without mapping the certificate used to authenticate to the user account, the ability to determine the identity of the individual user or group will not be available for forensic analysis.

NOTE: For directory bound systems, the technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Disable the Ability for an Admin to Disable Managed Preferences

A local administrator can bypass or disable managed preferences for their login session by holding down the Shift key if the key AdminMayDisableMCX is set to true. This setting _MUST_ be disabled to ensure that managed preferences are enforced for all users on the system.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.loginwindow"); (ObjC.unwrap(s.objectForKey("AdminMayDisableMCX")) == false && s.objectIsForcedForKey("AdminMayDisableMCX")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - AdminMayDisableMCX: false
  PayloadType: com.apple.loginwindow
```

# macOS Security Compliance Project: Enforce Enrollment in Mobile Device Management

You _MUST_ enroll your Mac in a Mobile Device Management (MDM) software.

User Approved MDM (UAMDM) enrollment or enrollment via Apple Business/Apple School Manager (ASM) is required to manage certain security settings. Currently these include:

* Allowed Kernel Extensions
* Allowed Approved System Extensions
* Privacy Preferences Policy Control Payload
* ExtensibleSingleSignOn
* FDEFileVault

In macOS 11, UAMDM grants Supervised status on a Mac, unlocking the following MDM features, which were previously locked behind ABM:

* Activation Lock Bypass
* Access to Bootstrap Tokens
* Scheduling Software Updates
* Query list and delete local users

## Check

```
/usr/bin/profiles status -type enrollment | /usr/bin/awk -F: '/MDM enrollment/ {print $2}' | /usr/bin/grep -c "Yes (User Approved)"
```

# macOS Security Compliance Project: Disable Messages App

The macOS built-in Messages.app _MUST_ be disabled.

The Messages.app establishes a connection to Apple's iCloud service, even when security controls to disable iCloud access have been put in place.

[IMPORTANT]
====
Preventing the launch of any application using the DeniedBinaries key will also prevent the launching of ad-hoc signed binaries and unsigned binaries.
====

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.alr"); var list = ObjC.unwrap(s.objectForKey("DenyList")) || []; (list.some(function(item) { return ObjC.unwrap(item.objectForKey("SigningID")) == "com.apple.MobileSMS"; }) && s.objectIsForcedForKey("DenyList")) ? "PASS" : "FAIL"'
```

# macOS Security Compliance Project: Disable Messages App

The macOS built-in Messages.app _MUST_ be disabled.

The Messages.app establishes a connection to Apple's iCloud service, even when security controls to disable iCloud access have been put in place.

[IMPORTANT]
====
Apple has deprecated the use of link:https://github.com/apple/device-management/blob/eb51fb0cb9626cac4717858556912c257a734ce0/mdm/profiles/com.apple.applicationaccess.new.yaml#L67-L70[application restriction controls], using these controls may not work as expected. Third party software may be required to fulfill the compliance requirements.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
function run() {
  let pref1 = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.applicationaccess.new')\
  .objectForKey('familyControlsEnabled'))
  let pathlist = $.NSUserDefaults.alloc.initWithSuiteName('com.apple.applicationaccess.new')\
  .objectForKey('pathBlackList').js
  for ( let app in pathlist ) {
      if ( ObjC.unwrap(pathlist[app]) == "/Applications/Messages.app" && pref1 == true ){
          return("true")
      }
  }
  return("false")
  }
EOS
```

## Configuration profile

```
- PayloadContent:
  - familyControlsEnabled: true
  - pathBlackList:
    - /Applications/Messages.app
  PayloadType: com.apple.applicationaccess.new
```

# macOS Security Compliance Project: Disable Apple Intelligence Summarize Messages

Apple Intelligence features such as Apple Messages Summary that use off device AI _MUST_ be disabled. Apple will not give a guarantee that the Apple Intelligence feature will stay on device, so it _MUST_ be disabled.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.MobileSMS')\
.objectForKey('messageSummarizationEnabled').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - messageSummarizationEnabled: false
  PayloadType: com.apple.MobileSMS
```

# macOS Security Compliance Project: Enforce multifactor authentication for network access to privileged accounts

The information system implements multifactor authentication for network access to privileged accounts.

NOTE: For directory bound systems:
The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Enforce multifactor authentication for network access to non-privileged accounts

The information system implements multifactor authentication for network access to non-privileged accounts.

NOTE: For directory bound systems:
The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Enable Apple Mobile File Integrity

Mobile file integrity _MUST_ be enabled.

## Check

```
/usr/sbin/nvram -p | /usr/bin/grep -c "amfi_get_out_of_my_way=1"
```

## Fix

```
/usr/sbin/nvram boot-args=""
```

# macOS Security Compliance Project: Disable Apple Intelligence Natural Language Editing in Calendar and Reminders

Apple Intelligence Features such as Natural Language Editing that use off device AI _MUST_ be disabled.

Apple Intelligence sends data to off device infrastructure, Private Cloud Compute (PCC), that is not directly controlled by the organization. Therefore, Apple Intelligence features that rely on off device processing _MUST_ be disabled unless explicitly approved by the organization.

This requirement helps ensure that organizational data is managed in accordance with established security, privacy, access-control, and data governance requirements.

[NOTE]
====
The reviewer MUST manually verify that the Declarative Device Management (DDM) configuration has been applied to the system.

To verify the declaration: Open System Settings, click on General. Scroll down and click on Device Management. Double click on the MDM enrollment profile to examine it. Scroll down to Device Declarations within that window and verify the setting has been applied.
====
[NOTE]
====
Disabling Siri or Siri AI also disables the use of Natural Language Editing and other Apple Intelligence features that use Siri or Siri AI.
====

# macOS Security Compliance Project: Network Storage Must Be Restricted

Network Storage _MUST_ be restricted.

NOTE: Apple's built in method using declarative device management method only allows you to set network storage management to Allowed, ReadOnly, and Disallowed.

## Check

```
/usr/bin/plutil -convert json /var/db/ManagedConfigurationFiles/DiskManagement/DiskManagement_Settings.plist -o - | /usr/bin/jq --raw-output '.Restrictions.NetworkStorage'
```

# macOS Security Compliance Project: Configure System Log Files Owned by Root and Group to Wheel

The system log files _MUST_ be owned by root.

System logs contain sensitive data about the system and users. If log files are set to only be readable and writable by system administrators, the risk is mitigated.

## Check

```
/usr/bin/stat -f '%Su:%Sg:%N' $(/usr/bin/grep -v '^#' /etc/newsyslog.conf | /usr/bin/awk '{ print $1 }') 2> /dev/null | /usr/bin/awk '!/^root:wheel:/{print $1}' | /usr/bin/wc -l | /usr/bin/tr -d ' '
```

## Fix

```
/usr/sbin/chown root:wheel $(/usr/bin/stat -f '%Su:%Sg:%N' $(/usr/bin/grep -v '^#' /etc/newsyslog.conf | /usr/bin/awk '{ print $1 }') 2> /dev/null | /usr/bin/awk -F":" '!/^root:wheel:/{print $3}')
```

# macOS Security Compliance Project: Configure System Log Files to Mode 640 or Less Permissive

The system logs _MUST_ be configured to be writable by root and readable only by the root user and group wheel. To achieve this, system log files _MUST_ be configured to mode 640 permissive or less; thereby preventing normal users from reading, modifying or deleting audit logs. System logs frequently contain sensitive information that could be used by an attacker. Setting the correct permissions mitigates this risk.

## Check

```
/usr/bin/stat -f '%A:%N' $(/usr/bin/grep -v '^#' /etc/newsyslog.conf | /usr/bin/awk '{ print $1 }') 2> /dev/null | /usr/bin/awk '!/640/{print $1}' | /usr/bin/wc -l | /usr/bin/tr -d ' '
```

## Fix

```
/bin/chmod 640 $(/usr/bin/stat -f '%A:%N' $(/usr/bin/grep -v '^#' /etc/newsyslog.conf | /usr/bin/awk '{ print $1 }') 2> /dev/null | /usr/bin/awk '!/640/{print $1}' | awk -F":" '!/640/{print $2}')
```

# macOS Security Compliance Project: Disable Network File System Service

Support for Network File Systems (NFS) services is non-essential and, therefore, _MUST_ be disabled.

## Check

```
isDisabled=$(/sbin/nfsd status | /usr/bin/awk '/nfsd service/ {print $NF}')
if [[ "$isDisabled" == "disabled" ]] && [[ -z $(/usr/bin/pgrep nfsd) ]]; then
  echo "pass"
else
  echo "fail"
fi
```

## Fix

```
/bin/launchctl disable system/com.apple.nfsd
/bin/rm -rf /etc/exports
```

# macOS Security Compliance Project: Non-Repudiation

Provide irrefutable evidence that an individual (or process acting on behalf of an individual) has performed organization-defined actions to be covered by non-repudiation.

Types of individual actions covered by non-repudiation include creating information, sending and receiving messages, and approving information. Non-repudiation protects against claims by authors of not having authored certain documents, senders of not having transmitted messages, receivers of not having received messages, and signatories of not having signed documents. Non-repudiation services can be used to determine if information originated from an individual or if an individual took specific actions (e.g., sending an email, signing a contract, approving a procurement request, or receiving specific information). Organizations obtain non-repudiation services by employing various techniques or mechanisms, including digital signatures and digital message receipts.

NOTE: This requirement is NA for this technology.

# macOS Security Compliance Project: Configure the System for Non-local Maintenance

Non-local maintenance and diagnostic activities are those activities conducted by individuals communicating through a network, either an external network or an internal network.

NOTE: This requirement is NA for this technology.

# macOS Security Compliance Project: Disable Apple Intelligence Notes Transcription

Apple Intelligence features such as Notes Transcription that use off device AI _MUST_ be disabled.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowNotesTranscription")) == false && s.objectIsForcedForKey("allowNotesTranscription")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowNotesTranscription: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable Apple Intelligence Notes Transcription Summary

Apple Intelligence features such as Notes Transcription Summary that use off device AI _MUST_ be disabled.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowNotesTranscriptionSummary")) == false && s.objectIsForcedForKey("allowNotesTranscriptionSummary")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowNotesTranscriptionSummary: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Configure the System to Notify upon Account Created Actions

The macOS should be configured to automatically notify system administrators and Information System Security Officers (ISSOs) when new accounts are created.

Once an attacker establishes initial access to a system, the attacker often attempts to create a persistent method of reestablishing and maintaining access by creating a new account. Configuring the information system to send a notification when new accounts are created is one method for mitigating this risk. A comprehensive account management process should not only notify when new accounts are created, but also maintain an audit record of accounts made. Such a process greatly reduces the risk that accounts will be surreptitiously created and provides logging that can be used for forensic purposes.

To enable notifications and audit logging of accounts created, many operating systems can be integrated with enterprise-level auditing mechanisms that meet or exceed this requirement.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Configure the System to Notify upon Account Disabled Actions

The macOS should be configured to automatically notify system administrators and Information System Security Officers (ISSOs) when accounts are disabled.

When operating system accounts are disabled, user accessibility is affected. Accounts are utilized for identifying individual operating system users or for identifying the operating system processes themselves. To detect and respond to events that affect user accessibility and system processing, operating systems should audit account disabling actions and, as required, notify system administrators and ISSOs so they can investigate the event. Such a capability greatly reduces the risk that operating system accessibility will be negatively affected for extended periods of time and also provides logging that can be used for forensic purposes.

To enable notifications and audit logging of disabled accounts, many operating systems can be integrated with enterprise-level auditing mechanisms that meet or exceed this requirement.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Configure the System to Notify upon Account Enabled Actions 

The macOS should be configured to automatically notify system administrators and Information System Security Officers (ISSOs) when accounts are enabled.

Once an attacker establishes initial access to a system, the attacker often attempts to create a persistent method of reestablishing and maintaining access by enabling a new or previously disabled account.  Configuring the information system to send a notification when  a new or disabled account is enabled is one method for mitigating this risk. A comprehensive account management process should not only notify when accounts are enabled, but also maintain an audit record of these actions.  Such a process greatly reduces the risk that accounts will be surreptitiously enabled and provides logging that can be used for forensic purposes.

To enable notifications and audit logging of enabled accounts, many operating systems can be integrated with enterprise-level auditing mechanisms that meet or exceed this requirement.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Configure the System to Notify upon Account Modified Actions

The macOS should be configured to automatically notify system administrators and Information System Security Officers (ISSOs) when accounts are modified.

Once an attacker establishes initial access to a system, the attacker often attempts to create a persistent method of reestablishing and maintaining access by modifying an existing account. Configuring the information system to send a notification when accounts are modified is one method for mitigating this risk. A comprehensive account management process should not only notify when new accounts are modified, but also maintain an audit record of these actions. Such a process greatly reduces the risk that accounts will be surreptitiously created and provides logging that can be used for forensic purposes.

To enable notifications and audit logging of modified account, many operating systems can be integrated with enterprise-level auditing mechanisms that meet or exceed this requirement.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Configure the System to Notify upon Account Removed Actions

The macOS should be configured to automatically notify system administrators and Information System Security Officers (ISSOs) when accounts are removed.

When operating system accounts are disabled, user accessibility is affected. Accounts are utilized for identifying individual operating system users or for identifying the operating system processes themselves. To detect and respond to events that affect user accessibility and system processing, operating systems should audit account removal actions and, as required, notify system administrators and ISSOs so they can investigate the event. Such a capability greatly reduces the risk that operating system accessibility will be negatively affected for extended periods of time and also provides logging that can be used for forensic purposes.

To enable notifications and audit logging of removed accounts, many operating systems can be integrated with enterprise-level auditing mechanisms that meet or exceed this requirement.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Configure the System to Notify upon Baseline Configuration Changes

The macOS should be configured to automatically notify system administrators, Information System Security Officers (ISSOs), and (IMOs) when baseline configurations are modified.

Unauthorized changes to the baseline configuration could make the system vulnerable to various attacks or allow unauthorized access to the operating system. Changes to operating system configurations can have unintended side effects, some of which may  present security threats. Detecting such changes and providing an automated response can help avoid unintended, negative consequences that could ultimately affect the state of the operating system.

To enable notifications and audit logging of changes made to baseline configurations, many operating systems can be integrated with enterprise-level auditing mechanisms that meet or exceed this requirement.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Obscure Passwords

The information system _IS_ configured to obscure feedback of authentication information during the authentication process to protect the information from possible exploitation by unauthorized individuals.

The inherent configuration of a macOS uses NSSecureTextField for any text field that receives a password, which automatically obscures text which is entered.

link:https://developer.apple.com/documentation/appkit/nssecuretextfield[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Enforce On Device Dictation

The system _MUST_ be configured for on device dictation.

By enforcing on device dictation this will mitigate the risk of unwanted data being sent to Apple.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("forceOnDeviceOnlyDictation")) == true && s.objectIsForcedForKey("forceOnDeviceOnlyDictation")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - forceOnDeviceOnlyDictation: true
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Enable Parental Controls

Parental Controls _MUST_ be enabled.

Control of program execution is a mechanism used to prevent program execution of unauthorized programs, which is critical to maintaining a secure system baseline.

Parental Controls on the macOS consist of many different payloads, which are set individually depending on the type of control required. Enabling parental controls allows for further configuration of these restrictions.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess.new"); (ObjC.unwrap(s.objectForKey("familyControlsEnabled")) == true && s.objectIsForcedForKey("familyControlsEnabled")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - familyControlsEnabled: true
  PayloadType: com.apple.applicationaccess.new
```

# macOS Security Compliance Project: Disable Password Autofill

Password Autofill _MUST_ be disabled.

The operating system allows users to save passwords and use the Password Autofill feature in Safari and compatible apps. To protect against malicious users gaining access to the system, this feature _MUST_ be disabled to prevent users from being prompted to save passwords in applications.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowPasswordAutoFill")) == false && s.objectIsForcedForKey("allowPasswordAutoFill")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowPasswordAutoFill: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Remove Password Hint From User Accounts

User accounts _MUST_ not contain password hints.

## Check

```
HINT=$(/usr/bin/dscl . -list /Users hint | /usr/bin/awk '{ print $2 }')

if [ -z "$HINT" ]; then
  echo "PASS"
else
  echo "FAIL"
fi
```

## Fix

```
for u in $(/usr/bin/dscl . -list /Users UniqueID | /usr/bin/awk '$2 > 500 {print $1}'); do
  /usr/bin/dscl . -delete /Users/$u hint
done
```

# macOS Security Compliance Project: Disable Proximity Based Password Sharing Requests

Proximity based password sharing requests _MUST_ be disabled.

The default behavior of macOS and iOS is to allow users to request passwords from other known devices. This feature _MUST_ be disabled to prevent passwords from being shared.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowPasswordProximityRequests")) == false && s.objectIsForcedForKey("allowPasswordProximityRequests")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowPasswordProximityRequests: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable Password Sharing

Password Sharing _MUST_ be disabled.

The default behavior of the operating system is to allow users to share a password over Airdrop between other macOS and iOS devices. This feature _MUST_ be disabled to prevent passwords from being shared.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowPasswordSharing")) == false && s.objectIsForcedForKey("allowPasswordSharing")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowPasswordSharing: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: The macOS system must uniquely identify peripherals before establishing a connection.

Without identifying devices, unidentified or unknown devices may be introduced, thereby facilitating malicious activity.

Peripherals include, but are not limited to, such devices as flash drives, external storage, and printers.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Disable Photos Enhanced Visual Search

Enhanced Visual Search _MUST_ be disabled in the Photos app.

The information system _MUST_ be configured to provide only essential capabilities. Disabling Enhanced Visual Search will mitigate the risk of unwanted data being sent to Apple.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.photos.shareddefaults')\
.objectForKey('IPXDefaultEnhancedVisualSearchEnabled').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - IPXDefaultEnhancedVisualSearchEnabled: false
  PayloadType: com.apple.photos.shareddefaults
```

# macOS Security Compliance Project: Remove Elements of Personally Identifiable Information from Datasets

Remove the following elements of personally identifiable information from datasets: organization-defined elements of personally identifiable information and evaluate organization-defined frequency for effectiveness of de-identification.

De-identification is the general term for the process of removing the association between a set of identifying data and the data subject. Many datasets contain information about individuals that can be used to distinguish or trace an individual's identity, such as name, social security number, date and place of birth, mother's maiden name, or biometric records. Datasets may also contain other information that is linked or linkable to an individual, such as medical, educational, financial, and employment information. Personally identifiable information is removed from datasets by trained individuals when such information is not (or no longer) necessary to satisfy the requirements envisioned for the data. For example, if the dataset is only used to produce aggregate statistics, the identifiers that are not needed for producing those statistics are removed. Removing identifiers improves privacy protection since information that is removed cannot be inadvertently disclosed or improperly used. Organizations may be subject to specific de-identification definitions or methods under applicable laws, regulations, or policies. Re-identification is a residual risk with de-identified data. Re-identification attacks can vary, including combining new datasets or other improvements in data analytics. Maintaining awareness of potential attacks and evaluating for the effectiveness of the de-identification over time support the management of this residual risk.

NOTE: This requirement is NA for this technology.

# macOS Security Compliance Project: Personally Identifiable Information Quality Operations

Check the accuracy, relevance, timeliness, and completeness of personally identifiable information across the information life cycle organization-defined frequency; and correct or delete inaccurate or outdated personally identifiable information.

Personally identifiable information quality operations include the steps that organizations take to confirm the accuracy and relevance of personally identifiable information throughout the information life cycle. The information life cycle includes the creation, collection, use, processing, storage, maintenance, dissemination, disclosure, and disposal of personally identifiable information. Personally identifiable information quality operations include editing and validating addresses as they are collected or entered into systems using automated address verification look-up application programming interfaces. Checking personally identifiable information quality includes the tracking of updates or changes to data over time, which enables organizations to know how and what personally identifiable information was changed should erroneous information be identified. The measures taken to protect personally identifiable information quality are based on the nature and context of the personally identifiable information, how it is to be used, how it was obtained, and the potential de-identification methods employed. The measures taken to validate the accuracy of personally identifiable information used to make determinations about the rights, benefits, or privileges of individuals covered under federal programs may be more comprehensive than the measures used to validate personally identifiable information used for less sensitive purposes.

NOTE: This requirement is NA for this technology.

# macOS Security Compliance Project: Display Policy Banner at Login Window

Displaying a standardized and approved use notification before granting access to the operating system ensures that users are provided with privacy and security notification verbiage that is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

System use notifications are required only for access via login interfaces with human users and are not required when such human interfaces do not exist.

The policy banner will show if a "PolicyBanner.rtf" or "PolicyBanner.rtfd" exists in the "/Library/Security" folder.

The banner text of the document _MUST_ read:

[source,text]
----
$ODV
----

## Check

```
/bin/ls -ld /Library/Security/PolicyBanner.rtf* | /usr/bin/wc -l | /usr/bin/tr -d ' '
```

## Fix

```
bannerText="$ODV"
/bin/mkdir /Library/Security/PolicyBanner.rtfd
/usr/bin/textutil -convert rtf -output /Library/Security/PolicyBanner.rtfd/TXT.rtf -stdin <<EOF
$bannerText
EOF
```

# macOS Security Compliance Project: Display Policy Banner at Remote Login

Remote login service _MUST_ be configured to display a policy banner at login.

Displaying a standardized and approved use notification before granting access to the operating system ensures that users are provided with privacy and security notification verbiage that is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

System use notifications are required only for access via login interfaces with human users and are not required when such human interfaces do not exist.

## Check

```
bannerText="$ODV"
test "$(cat /etc/banner)" = "$bannerText" && echo "1" || echo "0"
```

## Fix

```
bannerText="$ODV"
/bin/echo "${bannerText}" > /etc/banner
```

# macOS Security Compliance Project: Enforce SSH to Display Policy Banner

SSH _MUST_ be configured to display a policy banner.

Displaying a standardized and approved use notification before granting access to the operating system ensures that users are provided with privacy and security notification verbiage that is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

System use notifications are required only for access via login interfaces with human users and are not required when such human interfaces do not exist

NOTE: /etc/ssh/sshd_config will be automatically modified to its original state following any update or major upgrade to the operating system.

## Check

```
/usr/sbin/sshd -G | /usr/bin/grep -ic "^banner /etc/banner"
```

## Fix

```
include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')

if [[ -z $include_dir ]]; then
  /usr/bin/sed -i.bk "1s/.*/Include \/etc\/ssh\/sshd_config.d\/\*/" /etc/ssh/sshd_config
fi

/usr/bin/grep -qxF 'banner /etc/banner' "${include_dir}01-mscp-sshd.conf" 2>/dev/null || echo "banner /etc/banner" >> "${include_dir}01-mscp-sshd.conf"

for file in $(ls ${include_dir}); do
  if [[ "$file" == "100-macos.conf" ]]; then
      continue
  fi
  if [[ "$file" == "01-mscp-sshd.conf" ]]; then
      break
  fi
  /bin/mv ${include_dir}${file} ${include_dir}20-${file}
done
```

# macOS Security Compliance Project: Disable Power Nap

Power Nap _MUST_ be disabled.

NOTE: Power Nap allows your Mac to perform actions while a Mac is asleep. This can interfere with USB power and may cause devices such as smartcards to stop functioning until a reboot and must therefore be disabled on all applicable systems.

The following Macs support Power Nap:

* MacBook (Early 2015 and later)
* MacBook Air (Late 2010 and later)
* MacBook Pro (all models with Retina display)
* Mac mini (Late 2012 and later)
* iMac (Late 2012 and later)
* Mac Pro (Late 2013 and later)

## Check

```
/usr/bin/pmset -g custom | /usr/bin/awk '/powernap/ { sum+=$2 } END {print sum}'
```

## Fix

```
/usr/bin/pmset -a powernap 0
```

# macOS Security Compliance Project: Enable Power Nap

Power Nap _MUST_ be enabled.

NOTE: Power nap can interfere with USB power and may cause devices such as smartcards to stop functioning until a reboot.

The following Macs support Power Nap:

* MacBook (Early 2015 and later)
* MacBook Air (Late 2010 and later)
* MacBook Pro (all models with Retina display)
* Mac mini (Late 2012 and later)
* iMac (Late 2012 and later)
* Mac Pro (Late 2013 and later)

## Check

```
/usr/bin/pmset -g custom | /usr/bin/awk '/powernap/ { sum+=$2 } END {print sum}'
```

## Fix

```
/usr/bin/pmset -a powernap 1
```

# macOS Security Compliance Project: Must behave in predictable and documented manner

The information system behaves in a predictable and documented manner that reflects organizational and system objectives when invalid inputs are received.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Prevent Software From Executing at Higher Privilege Levels than Users Executing The Software

In certain situations, software applications/programs need to execute with elevated privileges to perform required functions. However, if the privileges required for execution are at a higher level than the privileges assigned to organizational users invoking such applications/programs, those users are indirectly provided with greater privileges than assigned by the organizations.Some programs and processes are required to operate at a higher privilege level and therefore should be excluded from the organization-defined software list after review.

The inherent configuration of the macOS does not allow for non-privileged users to be able to execute functions requiring privilege.

link:https://developer.apple.com/library/archive/documentation/Security/Conceptual/AuthenticationAndAuthorizationGuide/Permissions/Permissions.html[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Configure the System to Block Non-Privileged Users from Executing Privileged Functions

The information system _IS_ configured to block standard users from executing privileged functions.

Privileged functions include disabling, circumventing, or altering implemented security safeguards and countermeasures.

The inherent configuration of the macOS does not allow for non-privileged users to be able to execute functions requiring privilege.

link:https://developer.apple.com/library/archive/documentation/Security/Conceptual/AuthenticationAndAuthorizationGuide/Introduction/Introduction.html[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Configure the System to Prevent the Unauthorized Disclosure of Data via Shared Resources

The information system _IS_ configured to ensure that the unauthorized disclosure of data does not occur when resources are shared.

The inherent configuration of the macOS does not allow for resources to be shared between users without authorization.

link:https://developer.apple.com/library/archive/documentation/Security/Conceptual/AuthenticationAndAuthorizationGuide/Permissions/Permissions.html[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Implement the Privacy Principle of Minimization

Implement the privacy principle of minimization using organization-defined processes.

The principle of minimization states that organizations should only process personally identifiable information that is directly relevant and necessary to accomplish an authorized purpose and should only maintain personally identifiable information for as long as is necessary to accomplish the purpose. Organizations have processes in place, consistent with applicable laws and policies, to implement the principle of minimization.

NOTE: This requirement is NA for this technology.

# macOS Security Compliance Project: Disable Privacy Setup Services During Setup Assistant

The prompt for Privacy Setup services during Setup Assistant _MUST_ be disabled.

Organizations _MUST_ apply organization-wide configuration settings. The macOS Privacy Setup services prompt guides new users through enabling their own specific privacy settings; this is not essential and, therefore, _MUST_ be disabled to prevent against the risk of individuals electing privacy settings with the potential to override organization-wide settings.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.SetupAssistant.managed"); (ObjC.unwrap(s.objectForKey("SkipSetupItems").containsObject("Privacy")) == true && s.objectIsForcedForKey("SkipSetupItems")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - SkipSetupItems:
    - Privacy
  PayloadType: com.apple.SetupAssistant.managed
```

# macOS Security Compliance Project: Prohibit Remote Activation of Collaborative Computing Devices

The inherent configuration of the macOS _IS_ in compliance.

Apple has implemented a green light physically next to your camera that will glow when the camera is activated. There is an orange dot indicator by the Control Center pull down menu item to indicate when the system's microphone is listening or activated.

The macOS has built into the system, the ability to grant or deny access to the camera and microphone which requires the application to have an entitlement to use the device.

link:https://support.apple.com/guide/mac-help/use-the-built-in-camera-mchlp2980/mac[]

link:https://support.apple.com/guide/mac-help/control-access-to-your-camera-mchlf6d108da/mac[]

link:https://support.apple.com/guide/mac-help/control-access-to-your-microphone-on-mac-mchla1b1e1fe/12.0/mac/12.0[]

NOTE: The technology partially supports this requirement and cannot be configured to be in full compliance.

# macOS Security Compliance Project: Protect Against Denial of Service Attacks by Ensuring Rate-Limiting Measures on Network Interfaces

The macOS should be configured to prevent Denial of Service (DoS) attacks by enforcing rate-limiting measures on network interfaces.

DoS attacks leave authorized users unable to access information systems, devices, or other network resources due to the actions of a malicious cyber threat actor. When this occurs, the organization must operate at degraded capacity; often resulting in an inability to accomplish its mission.

To prevent DoS attacks by ensuring rate-limiting measures on network interfaces, many operating systems can be integrated with enterprise-level firewalls and networking equipment that meet or exceed this requirement.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Employ Automated Mechanisms for Account Management Functions

The organization should employ automated mechanisms to support the management of information system accounts.

The use of automated mechanisms prevents against human error and provide a faster and more efficient means of relaying time-sensitive information and account management.

To employ automated mechanisms for account management functions, many operating systems can be integrated with an enterprise-level directory service that meets or exceeds this requirement.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Provide Ability to Disconnect or Disable Remote Access

Without the ability to immediately disconnect or disable remote access, an attack or other compromise taking place would not be immediately stopped.Operating system remote access functionality must have the capability to immediately disconnect current users remotely accessing the information system and/or disable further remote access. The speed of disconnect or disablement varies based on the criticality of missions functions and the need to eliminate immediate or future remote access to organizational information systems.The remote access functionality (e.g., SSH) may implement features such as automatic disconnect (or user-initiated disconnect) in case of adverse information based on an indicator of compromise or attack.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Enforce Rapid Security Response Mechanism

Rapid security response mechanism _MUST_ be enabled.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowRapidSecurityResponseInstallation")) == true && s.objectIsForcedForKey("allowRapidSecurityResponseInstallation")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowRapidSecurityResponseInstallation: true
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable User Ability from Being Able to Undo Rapid Security Responses

Rapid security response (RSR) mechanism _MUST_ be enabled and the ability for the user to disable RSR _MUST_ be disabled.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowRapidSecurityResponseRemoval")) == false && s.objectIsForcedForKey("allowRapidSecurityResponseRemoval")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowRapidSecurityResponseRemoval: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Require Devices to Reauthenticate when Changing Authenticators

The macOS should be configured to require users to reauthenticate when the device authenticator is changed.

Without reauthentication, users may access resources or perform tasks for which they are not authorization. When operating systems provide the capability to change device authenticators, it is critical the device reauthenticate.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Require users to reauthenticate for privilege escalation

Without reauthentication, users may access resources or perform tasks for which they do not have authorization. When operating systems provide the capability to escalate a functional capability, it is critical the user reauthenticate.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Require users to reauthenticate when changing authenticators

Without reauthentication, users may access resources or perform tasks for which they do not have authorization. When operating systems provide the capability to change user authenticators, it is critical the user reauthenticate.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Enable Recovery Lock

A recovery lock password _MUST_ be enabled and set.

Single user mode, recovery mode, the Startup Manager, and several other tools are available on macOS by holding down specific key combinations during startup. Setting a recovery lock restricts access to these tools.

IMPORTANT: Recovery lock passwords are not supported on Intel devices. This rule is only applicable to Apple Silicon devices.

## Check

```
/usr/libexec/mdmclient QuerySecurityInfo 2>/dev/null | /usr/bin/grep -c "IsRecoveryLockEnabled = 1"
```

# macOS Security Compliance Project: Control remote access methods

The information system monitors and controls remote access methods.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Disable Removable Storage Devices

Removable media, such as USB connected external hard drives, thumb drives, and optical media, _MUST_ be disabled for users.

Disabling removable storage devices reduces the risks and known vulnerabilities of such devices (e.g., malicious code insertion)

[IMPORTANT]
====
Some organizations rely on the use of removable media for storing and sharing data. Information System Security Officers (ISSOs) may make the risk-based decision not to disable external hard drives to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

[IMPORTANT]
====
Apple has deprecated the use of link:https://github.com/apple/device-management/blob/eb51fb0cb9626cac4717858556912c257a734ce0/mdm/profiles/com.apple.systemuiserver.yaml#L4-L8[media mount controls], using these controls may not work as expected. Third party software may be required to fulfill the compliance requirements.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.systemuiserver')\
.objectForKey('mount-controls'))["harddisk-external"]
EOS
```

## Configuration profile

```
- PayloadContent:
  - mount-controls:
      harddisk-external:
      - alert
      - eject
  PayloadType: com.apple.systemuiserver
```

# macOS Security Compliance Project: Must remove all software components after updated versions installed

Previous versions of software components that are not removed from the information system after updates have been installed may be exploited by adversaries. Some information technology products may remove older versions of software automatically from the information system.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Ensure all Federal Laws, Executive Orders, Directives, Policies, Regulations, Standards, and Guidance for Authentication to a Cryptographic Module are Met

The inherent configuration of the macOS _IS_ in compliance by implementing mechanisms for authentication to a cryptographic module that meet the requirements of all applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication

macOS contains many open source projects that may use their own cryptographic libraries typically for the purposes of maintaining platform independence. These services are not covered by the Apple FIPS Validation of the CoreCrypto and CoreCrypto Kernel modules.

Apple is committed to the FIPS validation process and historically has always submitted and validated the cryptographic modules in their operating systems.

link:https://csrc.nist.gov/Projects/cryptographic-module-validation-program/validated-modules[]

link:https://support.apple.com/guide/certifications/about-apple-security-certifications-apc30d0ed034/web[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Disable Root Login

To assure individual accountability and prevent unauthorized access, logging in as root at the login window _MUST_ be disabled.

The macOS system _MUST_ require individuals to be authenticated with an individual authenticator prior to using a group authenticator, and administrator users _MUST_ never log in directly as root.

## Check

```
/usr/bin/dscl '/Local/Default' read '/Users/root' AuthenticationAuthority 2>/dev/null | /usr/bin/grep -c 'AuthenticationAuthority'
```

## Fix

```
/usr/bin/fdesetup remove -user root
/usr/bin/dscl '/Local/Default' delete '/Users/root' AuthenticationAuthority
```

# macOS Security Compliance Project: Ensure Advertising Privacy Protection in Safari Is Enabled

Allow privacy-preserving measurement of ad effectiveness _MUST_ be enabled in Safari.

## Check

```
/usr/bin/profiles -P -o stdout | /usr/bin/grep -c '"WebKitPreferences.privateClickMeasurementEnabled" = 1' | /usr/bin/awk '{ if ($1 >= 1) {print "1"} else {print "0"}}'
```

## Configuration profile

```
- PayloadContent:
  - WebKitPreferences.privateClickMeasurementEnabled: true
  PayloadType: com.apple.Safari
```

# macOS Security Compliance Project: Ensure Clearing of Browsing History in Safari Is Disabled

Clearing of browser history _MUST_ be disabled in Safari.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowSafariHistoryClearing")) == false && s.objectIsForcedForKey("allowSafariHistoryClearing")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowSafariHistoryClearing: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable Automatic Opening of Safe Files in Safari

Open "safe" files after downloading _MUST_ be disabled in Safari.

## Check

```
/usr/bin/profiles -P -o stdout | /usr/bin/grep -c 'AutoOpenSafeDownloads = 0' | /usr/bin/awk '{ if ($1 >= 1) {print "1"} else {print "0"}}'
```

## Configuration profile

```
- PayloadContent:
  - AutoOpenSafeDownloads: false
  PayloadType: com.apple.Safari
```

# macOS Security Compliance Project: Ensure Prevent Cross-site Tracking in Safari Is Enabled

Prevent cross-site tracking _MUST_ be enabled in Safari.

## Check

```
/usr/bin/profiles -P -o stdout | /usr/bin/grep -cE '"WebKitPreferences.storageBlockingPolicy" = 1|"WebKitStorageBlockingPolicy" = 1|"BlockStoragePolicy" =2' | /usr/bin/awk '{ if ($1 >= 1) {print "1"} else {print "0"}}'
```

## Configuration profile

```
- PayloadContent:
  - WebKitPreferences.storageBlockingPolicy: 1
  - WebKitStorageBlockingPolicy: 1
  - BlockStoragePolicy: 2
  PayloadType: com.apple.Safari
```

# macOS Security Compliance Project: Ensure Private Browsing in Safari Is Disabled

Private browsing _MUST_ be disabled in Safari.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowSafariPrivateBrowsing")) == false && s.objectIsForcedForKey("allowSafariPrivateBrowsing")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowSafariPrivateBrowsing: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable Apple Intelligence Safari Reader Summary

Apple Intelligence features such as Safari Reader Summary that use off device AI _MUST_ be disabled.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowSafariSummary")) == false && s.objectIsForcedForKey("allowSafariSummary")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowSafariSummary: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Ensure Show Full Website Address in Safari Is Enabled

Show full website address _MUST_ be enabled in Safari.

## Check

```
/usr/bin/profiles -P -o stdout | /usr/bin/grep -c 'ShowFullURLInSmartSearchField = 1' | /usr/bin/awk '{ if ($1 >= 1) {print "1"} else {print "0"}}'
```

## Configuration profile

```
- PayloadContent:
  - ShowFullURLInSmartSearchField: true
  PayloadType: com.apple.Safari
```

# macOS Security Compliance Project: Ensure Show Safari shows the Status Bar is Enabled

Safari _MUST_ be configured to show the status bar.

## Check

```
/usr/bin/profiles -P -o stdout | /usr/bin/grep -c 'ShowOverlayStatusBar = 1' | /usr/bin/awk '{ if ($1 >= 1) {print "1"} else {print "0"}}'
```

## Configuration profile

```
- PayloadContent:
  - ShowOverlayStatusBar: true
  PayloadType: com.apple.Safari
```

# macOS Security Compliance Project: Ensure Warn When Visiting A Fraudulent Website in Safari Is Enabled

Warn when visiting a fraudulent website _MUST_ be enabled in Safari.

## Check

```
/usr/bin/profiles -P -o stdout | /usr/bin/grep -c 'WarnAboutFraudulentWebsites = 1' | /usr/bin/awk '{ if ($1 >= 1) {print "1"} else {print "0"}}'
```

## Configuration profile

```
- PayloadContent:
  - WarnAboutFraudulentWebsites: true
  PayloadType: com.apple.Safari
```

# macOS Security Compliance Project: Enforce Screen Saver at Login Window

A default screen saver _MUST_ be configured to display at the login window and _MUST_ not display any sensitive information.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.screensaver')\
.objectForKey('moduleName').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - moduleName: Tahoe
  PayloadType: com.apple.screensaver
```

# macOS Security Compliance Project: Ensure Allow Screenshots and Screen Recording is Set to Disabled

Screenshots and screen recordings _MUST_ be disabled.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowScreenShot")) == false && s.objectIsForcedForKey("allowScreenShot")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowScreenShot: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Ensure Secure Boot Level Set to Full

The Secure Boot security setting _MUST_ be set to full.

Full security is the default Secure Boot setting in macOS. During startup, when Secure Boot is set to full security, the Mac will verify the integrity of the operating system before allowing the operating system to boot.

NOTE: This will only return a proper result on a T2 or Apple Silicon Macs.

## Check

```
/usr/libexec/mdmclient QuerySecurityInfo 2>/dev/null | /usr/bin/grep -c "SecureBootLevel = full"
```

# macOS Security Compliance Project: Protected Storage for Cryptographic Keys

A system _IS_ configured to provide protected storage for cryptographic keys either by hardware protected key store or an organizationally defined safeguard.

Macs with Apple Silicon or T2 processors provide protected storage for cryptographic keys via the secure enclave.

link:https://support.apple.com/guide/security/secure-enclave-sec59b0b31ff/1/web/1[]

NOTE: This will only return a proper result on a T2 or Apple Silicon Macs.
NOTE: All iOS/iPadOS and visionOS devices meet this requirement.

## Check

```
/usr/sbin/ioreg -w 0 -c AppleSEPManager | /usr/bin/grep -q 'AppleSEPManager'; /bin/echo $?
```

# macOS Security Compliance Project: Secure Name Address Resolution Service

The information system requests and performs data origin authentication and data integrity verification on the name/address resolution responses the system receives from authoritative sources.

NOTE: macOS supports encrypted DNS settings with the com.apple.dnsSettings.managed payload, however, the system must be integrated with a DNS server that supports encrypted DNS. link:https://developer.apple.com/documentation/devicemanagement/dnssettings[]

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Configure the System to Separate User and System Functionality

The information system _IS_ configured to separate user and system functionality.

Operating system management functionality includes functions necessary for administration and requires privileged user access. Allowing non-privileged users to access operating system management functionality capabilities increases the risk that non-privileged users may obtain elevated privileges. Operating system management functionality includes functions necessary to administer console, network components, workstations, or servers and typically requires privileged user access.

The inherent configuration of the macOS allows only privileged users to access operating system management functionalities.

link:https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/DesigningDaemons.html[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Enforce FileVault in Setup Assistant

FileVault _MUST_ be enforced in Setup Assistant.

The information system implements cryptographic mechanisms to protect the confidentiality and integrity of information stored on digital media during transport outside of controlled areas.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.MCX.FileVault2')\
.objectForKey('ForceEnableInSetupAssistant')
EOS
```

## Configuration profile

```
- PayloadContent:
  - ForceEnableInSetupAssistant: true
  - Enable: true
  PayloadType: com.apple.MCX.FileVault2
```

# macOS Security Compliance Project: Ensure System Integrity Protection is Enabled

System Integrity Protection (SIP) _MUST_ be enabled.

SIP is vital to protecting the integrity of the system as it prevents malicious users and software from making unauthorized and/or unintended modifications to protected files and folders; ensures the presence of an audit record generation capability for defined auditable events for all operating system components; protects audit tools from unauthorized access, modification, and deletion; restricts the root user account and limits the actions that the root user can perform on protected parts of the macOS; and prevents non-privileged users from granting other users direct access to the contents of their home directories and folders.

NOTE: SIP is enabled by default in macOS.

## Check

```
/usr/bin/csrutil status | /usr/bin/grep -c 'System Integrity Protection status: enabled.'
```

## Fix

```
/usr/bin/csrutil enable
```

# macOS Security Compliance Project: Disable Siri Setup during Setup Assistant

The prompt for Siri during Setup Assistant _MUST_ be disabled.

Organizations _MUST_ apply organization-wide configuration settings. The macOS Siri Assistant Setup prompt guides new users through enabling their own specific Siri settings; this is not essential and, therefore, _MUST_ be disabled to prevent against the risk of individuals electing Siri settings with the potential to override organization-wide settings.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.SetupAssistant.managed"); (ObjC.unwrap(s.objectForKey("SkipSetupItems").containsObject("Siri")) == true && s.objectIsForcedForKey("SkipSetupItems")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - SkipSetupItems:
    - Siri
  PayloadType: com.apple.SetupAssistant.managed
```

# macOS Security Compliance Project: Disable Apple Intelligence During Setup Assistant

The prompt for setting up Apple Intelligence during Setup Assistant _MUST_ be disabled.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.SetupAssistant.managed"); (ObjC.unwrap(s.objectForKey("SkipSetupItems").containsObject("Intelligence")) == true && s.objectIsForcedForKey("SkipSetupItems")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - SkipSetupItems:
    - Intelligence
  PayloadType: com.apple.SetupAssistant.managed
```

# macOS Security Compliance Project: Disable Screen Time Prompt During Setup Assistant

The prompt for Screen Time setup during Setup Assistant _MUST_ be disabled.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.SetupAssistant.managed"); (ObjC.unwrap(s.objectForKey("SkipSetupItems").containsObject("ScreenTime")) == true && s.objectIsForcedForKey("SkipSetupItems")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - SkipSetupItems:
    - ScreenTime
  PayloadType: com.apple.SetupAssistant.managed
```

# macOS Security Compliance Project: Disable Unlock with Apple Watch During Setup Assistant

The prompt for Apple Watch unlock setup during Setup Assistant _MUST_ be disabled.

Disabling Apple watches is a necessary step to ensuring that the information system retains a session lock until the user reestablishes access using an authorized identification and authentication procedures.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.SetupAssistant.managed"); (ObjC.unwrap(s.objectForKey("SkipSetupItems").containsObject("WatchMigration")) == true && s.objectIsForcedForKey("SkipSetupItems")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - SkipSetupItems:
    - WatchMigration
  PayloadType: com.apple.SetupAssistant.managed
```

# macOS Security Compliance Project: Ensure Sleep and Display Sleep Is Enabled on Apple Silicon Devices

Apple Silicon MacBooks should set sleep timeout to 15 minutes (900 seconds) or less and the display sleep timeout should be 10 minutes (600 seconds) or less but less than the sleep setting.

## Check

```
error_count=0
if /usr/sbin/system_profiler SPHardwareDataType 2>/dev/null  | /usr/bin/grep -Ei "MacBook|Mac[0-9]" > /dev/null ; then
  cpuType=$(/usr/sbin/sysctl -n machdep.cpu.brand_string)
  if echo "$cpuType" | grep -q "Apple"; then
    sleepMode=$(/usr/bin/pmset -b -g | /usr/bin/grep '^\s*sleep' 2>&1 | /usr/bin/awk '{print $2}')
    displaysleepMode=$(/usr/bin/pmset -b -g | /usr/bin/grep displaysleep 2>&1 | /usr/bin/awk '{print $2}')
    if [[ "$sleepMode" == "" ]] || [[ "$sleepMode" -gt 15 ]]; then
      ((error_count++))
    fi
    if [[ "$displaysleepMode" == "" ]] || [[ "$displaysleepMode" -gt 10 ]] || [[ "$displaysleepMode" -gt "$sleepMode" ]]; then
      ((error_count++))
    fi
  fi
fi
echo "$error_count"
```

## Fix

```
/usr/bin/pmset -a sleep 15
/usr/bin/pmset -a displaysleep 10
```

# macOS Security Compliance Project: Ensure Software Update Deferment Is Less Than or Equal to $ODV Days

Software updates _MUST_ be deferred for $ODV days or less.

If you need to defer software updates, create a Restrictions profile using the com.apple.applicationaccess domain and the key enforcedSoftwareUpdateDelay.

## Check

```
configprofile=$(/usr/bin/osascript -l JavaScript << EOS
function run() {
  let timeout = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.applicationaccess')\
.objectForKey('enforcedSoftwareUpdateDelay')) || 0
  if ( timeout <= $ODV ) {
    return("true")
  } else {
    return("false")
  }
}
EOS
)

ddmJSON=$(/usr/bin/plutil -convert json /var/db/softwareupdate/SoftwareUpdateDDMStatePersistence.plist -o - )
minorDDM=$(echo $ddmJSON | /usr/bin/jq .SUCorePersistedStatePolicyFields.SUCoreDDMDeclarationGlobalSettings.minorOSDeferralPeriod)
systemDDM=$(echo $ddmJSON | /usr/bin/jq .SUCorePersistedStatePolicyFields.SUCoreDDMDeclarationGlobalSettings.systemUpdatesDeferralPeriod)

if [[ ($minorDDM -gt $ODV || $systemDDM -gt $ODV) || $configprofile != "true" ]]; then
  echo "false"
else
  echo "true"
fi
```

## Configuration profile

```
- PayloadContent:
  - enforcedSoftwareUpdateDelay: $ODV
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Limit SSH to FIPS Compliant Connections

SSH _MUST_ be configured to limit the Ciphers, HostbasedAcceptedAlgorithms, HostKeyAlgorithms, KexAlgorithms, MACs, PubkeyAcceptedAlgorithms, CASignatureAlgorithms to algorithms that are FIPS 140 validated.

FIPS 140-3 is the current standard for validating that mechanisms used to access cryptographic modules utilize authentication that meet federal requirements.

Operating systems utilizing encryption _MUST_ use FIPS validated mechanisms for authenticating to cryptographic modules.

NOTE: For more information on FIPS compliance with the version of SSH included in the macOS, the manual page apple_ssh_and_fips has additional information.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

## Check

```
fips_ssh_config=("Ciphers aes128-gcm@openssh.com" "HostbasedAcceptedAlgorithms ecdsa-sha2-nistp256,ecdsa-sha2-nistp256-cert-v01@openssh.com" "HostKeyAlgorithms ecdsa-sha2-nistp256-cert-v01@openssh.com,sk-ecdsa-sha2-nistp256-cert-v01@openssh.com,ecdsa-sha2-nistp256,sk-ecdsa-sha2-nistp256@openssh.com" "KexAlgorithms ecdh-sha2-nistp256" "MACs hmac-sha2-256-etm@openssh.com,hmac-sha2-256" "PubkeyAcceptedAlgorithms ecdsa-sha2-nistp256,ecdsa-sha2-nistp256-cert-v01@openssh.com,sk-ecdsa-sha2-nistp256-cert-v01@openssh.com" "CASignatureAlgorithms ecdsa-sha2-nistp256,sk-ecdsa-sha2-nistp256@openssh.com")
total=0
ret="pass"
for config in $fips_ssh_config; do
  if [[ "$ret" == "fail" ]]; then
    break
  fi
  for u in $(/usr/bin/dscl . list /users shell | /usr/bin/egrep -v '(^_)|(root)|(/usr/bin/false)' | /usr/bin/awk '{print $1}'); do
    sshCheck=$(/usr/bin/sudo -u $u /usr/bin/ssh -tt -G . | /usr/bin/tr -d '\r' | /usr/bin/grep -F -x -i -c "$config")
    if [[ "$sshCheck" == "0" ]]; then
      ret="fail"
      break
    fi
  done
done
echo $ret
```

## Fix

```
if [ -f /etc/ssh/crypto.conf ] && /usr/bin/grep -q "Include /etc/ssh/crypto.conf" /etc/ssh/ssh_config.d/100-macos.conf 2>/dev/null; then
  /bin/ln -fs /etc/ssh/crypto/fips.conf /etc/ssh/crypto.conf
fi
include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/ssh_config | /usr/bin/tr -d '*')

fips_ssh_config=("Ciphers aes128-gcm@openssh.com" "HostbasedAcceptedAlgorithms ecdsa-sha2-nistp256,ecdsa-sha2-nistp256-cert-v01@openssh.com" "HostKeyAlgorithms ecdsa-sha2-nistp256-cert-v01@openssh.com,sk-ecdsa-sha2-nistp256-cert-v01@openssh.com,ecdsa-sha2-nistp256,sk-ecdsa-sha2-nistp256@openssh.com" "KexAlgorithms ecdh-sha2-nistp256" "MACs hmac-sha2-256-etm@openssh.com,hmac-sha2-256" "PubkeyAcceptedAlgorithms ecdsa-sha2-nistp256,ecdsa-sha2-nistp256-cert-v01@openssh.com,sk-ecdsa-sha2-nistp256-cert-v01@openssh.com" "CASignatureAlgorithms ecdsa-sha2-nistp256,sk-ecdsa-sha2-nistp256@openssh.com")
for ssh_config in $fips_ssh_config; do
  ssh_setting=$(echo $ssh_config | /usr/bin/cut -d " " -f1)
  /usr/bin/grep -qEi "^$ssh_setting" "${include_dir}01-mscp-ssh.conf" && /usr/bin/sed -i "" "s/^$ssh_setting.*/${ssh_config}/" "${include_dir}01-mscp-ssh.conf" || echo "$ssh_config" >> "${include_dir}01-mscp-ssh.conf"
  for u in $(/usr/bin/dscl . list /users shell | /usr/bin/egrep -v '(^_)|(root)|(/usr/bin/false)' | /usr/bin/awk '{print $1}'); do
    user_home=$(/usr/bin/dscl . -read "/Users/$u" NFSHomeDirectory | /usr/bin/cut -d " " -f2-)
    user_ssh_config="$user_home/.ssh/config"
    config=$(/usr/bin/sudo -u "$u" /usr/bin/ssh -tt-Gv . 2>&1)
    configfiles=$(echo "$config" | /usr/bin/awk '/Reading configuration data/ {print $NF}'| /usr/bin/tr -d '\r')
    configarray=( ${(f)configfiles} )
    if ! echo $config | /usr/bin/grep -q -i "$ssh_config" ; then
      for c in $configarray; do
        if [[ "$c" == "/etc/ssh/crypto.conf" ]]; then
          continue
        fi

        /usr/bin/sudo -u "$u" /usr/bin/grep -qEi "^$ssh_setting" "$c" && /usr/bin/sudo -u "$u" /usr/bin/sed -i "" "s/^$ssh_setting.*/${ssh_config}/I" "$c"
        if [[ "$c" =~ ".ssh/config" ]]; then
          if /usr/bin/sudo -u "$u" /usr/bin/grep -qEi "$ssh_setting" "$c" 2> /dev/null; then
            if old_file=$(/usr/bin/sudo -u "$u" /bin/cat "$user_ssh_config"); then
              {
                echo "$ssh_config"
                echo "$old_file"
              } | /usr/bin/sudo -u "$u" /usr/bin/tee "$user_ssh_config" > /dev/null
            fi
          fi
        fi
      done
    fi
  done
done
```

# macOS Security Compliance Project: Configure SSH for Post Quantum Cryptographic HostKeyAlgorithms.

If SSH is used then it _MUST_ be configured for a hybrid Post Quantum Cryptographic (PQC) HostKeyAlgorithms.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

IMPORTANT: The SSH configuration requires openSSH 10.6p1 or higher to support the hybrid Post Quantum Cryptographic (PQC) HostKeyAlgorithms which is included in macOS Golden Gate 27.3

## Check

```
ret="pass"
  for u in $(/usr/bin/dscl . list /users shell | /usr/bin/egrep -v '(^_)|(root)|(/usr/bin/false)' | /usr/bin/awk '{print $1}'); do
    sshCheck=$(/usr/bin/sudo -u $u /usr/bin/ssh -tt -G . | /usr/bin/awk 'tolower($1)=="hostkeyalgorithms"{print $2}' | /usr/bin/grep -i -c -E '^ssh-mldsa44-ed25519(,|$)')
    if [[ "$sshCheck" == "0" ]]; then
      ret="fail"
      break
    fi
done
echo $ret
```

## Fix

```
if /usr/bin/ssh -Q key | /usr/bin/grep -qx 'ssh-mldsa44-ed25519'; then
  config=$(/usr/bin/ssh -tt -G . 2>/dev/null)
  hostkey=$(echo "$config" | /usr/bin/awk 'tolower($1) ~ /hostkeyalgorithms/{print $2}')
  hostkey=${hostkey#ssh-mldsa44-ed25519,}
  global_ssh_config="HostKeyAlgorithms ssh-mldsa44-ed25519,${hostkey}"

  include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/ssh_config | /usr/bin/tr -d '*')

  for u in $(/usr/bin/dscl . list /users shell | /usr/bin/egrep -v '(^_)|(root)|(/usr/bin/false)' | /usr/bin/awk '{print $1}'); do
    ssh_setting=$(echo $global_ssh_config | /usr/bin/cut -d " " -f1)
    /usr/bin/grep -qEi "^[[:space:]]*$ssh_setting" "${include_dir}01-mscp-ssh.conf" 2>/dev/null && /usr/bin/sed -i "" "s/^[[:space:]]*$ssh_setting.*/${global_ssh_config}/" "${include_dir}01-mscp-ssh.conf" || echo "$global_ssh_config" >> "${include_dir}01-mscp-ssh.conf"
      userconfig=$(/usr/bin/sudo -u $u /usr/bin/ssh -tt -Gv . 2>&1)
      hostkey=$(echo "$userconfig" | /usr/bin/awk 'tolower($1) ~ /hostkeyalgorithms/{print $2}')
      hostkey=${hostkey#ssh-mldsa44-ed25519,}
      ssh_config=("HostKeyAlgorithms ssh-mldsa44-ed25519,${hostkey}")
      configfiles=$(echo "$userconfig" | /usr/bin/awk '/Reading configuration data/ {print $NF}'| /usr/bin/tr -d '\r')
      configarray=( ${(f)configfiles} )
      if ! echo $userconfig | /usr/bin/grep -q -i "$ssh_config" 2>/dev/null; then
        for c in $configarray; do
          if [[ "$c" == "/etc/ssh/crypto.conf" ]]; then
            continue
          fi

          if [[ "$c" =~ ".ssh/config" ]]; then
            if /usr/bin/grep -qEi "^[[:space:]]*$ssh_setting" "$c" 2> /dev/null; then
              home=$(/usr/bin/dscl . read /Users/$u NFSHomeDirectory | /usr/bin/awk '{print $2}')
              old_file=$(cat "$home/.ssh/config")

              printf '%s\n' "$ssh_config" > "$home/.ssh/config"
              printf '%s\n' "$old_file" >> "$home/.ssh/config"
              break
            fi
          fi
          /usr/bin/sudo -u $u /usr/bin/grep -qEi "^[[:space:]]*$ssh_setting" "$c" && /usr/bin/sed -i "" "s/^[[:space:]]*$ssh_setting.*/${ssh_config}/I" "$c"
        done
      fi
  done
else
  echo "openSSH does not support mldsa44-ed25519, you must upgrade to OpenSSH 10.6p1 or later (which is included in macOS Golden Gate 27.3 or later) to support the hybrid Post Quantum Cryptographic (PQC) HostKeyAlgorithms."
fi
```

# macOS Security Compliance Project: Configure SSH for Post Quantum Cryptographic Key Exchange.

If SSH is used then it _MUST_ be configured for a hybrid Post Quantum Cryptographic (PQC) key exchange.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

## Check

```
ret="pass"
  for u in $(/usr/bin/dscl . list /users shell | /usr/bin/egrep -v '(^_)|(root)|(/usr/bin/false)' | /usr/bin/awk '{print $1}'); do
    sshCheck=$(/usr/bin/sudo -u $u /usr/bin/ssh -tt -G . | /usr/bin/awk 'tolower($1)=="kexalgorithms"{print $2}' | /usr/bin/grep -i -c -E '^mlkem768x25519-sha256,sntrup761x25519-sha512(,|$)')
    if [[ "$sshCheck" == "0" ]]; then
      ret="fail"
      break
    fi
done
echo $ret
```

## Fix

```
config=$(/usr/bin/ssh -tt -G . 2>/dev/null)
kex=$(echo "$config" | /usr/bin/awk 'tolower($1) ~ /kexalgorithms/{print $2}')
kex=${kex#mlkem768x25519-sha256,sntrup761x25519-sha512,}
global_ssh_config="KexAlgorithms mlkem768x25519-sha256,sntrup761x25519-sha512,${kex}"

include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/ssh_config | /usr/bin/tr -d '*')

for u in $(/usr/bin/dscl . list /users shell | /usr/bin/egrep -v '(^_)|(root)|(/usr/bin/false)' | /usr/bin/awk '{print $1}'); do
  ssh_setting=$(echo $global_ssh_config | /usr/bin/cut -d " " -f1)
  /usr/bin/grep -qEi "^[[:space:]]*$ssh_setting" "${include_dir}01-mscp-ssh.conf" 2>/dev/null && /usr/bin/sed -i "" "s/^[[:space:]]*$ssh_setting.*/${global_ssh_config}/" "${include_dir}01-mscp-ssh.conf" || echo "$global_ssh_config" >> "${include_dir}01-mscp-ssh.conf"
    userconfig=$(/usr/bin/sudo -u $u /usr/bin/ssh -tt -Gv . 2>&1)
    kex=$(echo "$userconfig" | /usr/bin/awk 'tolower($1) ~ /kexalgorithms/{print $2}')
    kex=${kex#mlkem768x25519-sha256,sntrup761x25519-sha512,}
    ssh_config=("KexAlgorithms mlkem768x25519-sha256,sntrup761x25519-sha512,${kex}")
    configfiles=$(echo "$userconfig" | /usr/bin/awk '/Reading configuration data/ {print $NF}'| /usr/bin/tr -d '\r')
    configarray=( ${(f)configfiles} )
    if ! echo $userconfig | /usr/bin/grep -q -i "$ssh_config" 2>/dev/null; then
      for c in $configarray; do
        if [[ "$c" == "/etc/ssh/crypto.conf" ]]; then
          continue
        fi

        if [[ "$c" =~ ".ssh/config" ]]; then
          if /usr/bin/grep -qEi "^[[:space:]]*$ssh_setting" "$c" 2> /dev/null; then
            home=$(/usr/bin/dscl . read /Users/$u NFSHomeDirectory | /usr/bin/awk '{print $2}')
            old_file=$(cat "$home/.ssh/config")

            printf '%s\n' "$ssh_config" > "$home/.ssh/config"
            printf '%s\n' "$old_file" >> "$home/.ssh/config"
            break
          fi
        fi
        /usr/bin/sudo -u $u /usr/bin/grep -qEi "^[[:space:]]*$ssh_setting" "$c" && /usr/bin/sed -i "" "s/^[[:space:]]*$ssh_setting.*/${ssh_config}/I" "$c"
      done
    fi
done
```

# macOS Security Compliance Project: Configure SSH for Post Quantum Cryptographic PubkeyAcceptedAlgorithms.

If SSH is used then it _MUST_ be configured for a hybrid Post Quantum Cryptographic (PQC) PubkeyAcceptedAlgorithms.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

IMPORTANT: The SSH configuration requires openSSH 10.6p1 or higher to support the hybrid Post Quantum Cryptographic (PQC) PubkeyAcceptedAlgorithms which is included in macOS Golden Gate 27.3.

## Check

```
ret="pass"
  for u in $(/usr/bin/dscl . list /users shell | /usr/bin/egrep -v '(^_)|(root)|(/usr/bin/false)' | /usr/bin/awk '{print $1}'); do
    sshCheck=$(/usr/bin/sudo -u $u /usr/bin/ssh -tt -G . | /usr/bin/awk 'tolower($1)=="pubkeyacceptedalgorithms"{print $2}' | /usr/bin/grep -i -c -E '^ssh-mldsa44-ed25519(,|$)')
    if [[ "$sshCheck" == "0" ]]; then
      ret="fail"
      break
    fi
done
echo $ret
```

## Fix

```
if /usr/bin/ssh -Q key | /usr/bin/grep -qx 'ssh-mldsa44-ed25519'; then
  config=$(/usr/bin/ssh -tt -G . 2>/dev/null)
  pubkey=$(echo "$config" | /usr/bin/awk 'tolower($1) ~ /pubkeyacceptedalgorithms/{print $2}')
  pubkey=${pubkey#ssh-mldsa44-ed25519,}
  global_ssh_config="PubkeyAcceptedAlgorithms ssh-mldsa44-ed25519,${pubkey}"

  include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/ssh_config | /usr/bin/tr -d '*')

  for u in $(/usr/bin/dscl . list /users shell | /usr/bin/egrep -v '(^_)|(root)|(/usr/bin/false)' | /usr/bin/awk '{print $1}'); do
    ssh_setting=$(echo $global_ssh_config | /usr/bin/cut -d " " -f1)
    /usr/bin/grep -qEi "^[[:space:]]*$ssh_setting" "${include_dir}01-mscp-ssh.conf" 2>/dev/null && /usr/bin/sed -i "" "s/^[[:space:]]*$ssh_setting.*/${global_ssh_config}/" "${include_dir}01-mscp-ssh.conf" || echo "$global_ssh_config" >> "${include_dir}01-mscp-ssh.conf"
      userconfig=$(/usr/bin/sudo -u $u /usr/bin/ssh -tt -Gv . 2>&1)
      pubkey=$(echo "$userconfig" | /usr/bin/awk 'tolower($1) ~ /pubkeyacceptedalgorithms/{print $2}')
      pubkey=${pubkey#ssh-mldsa44-ed25519,}
      ssh_config=("PubkeyAcceptedAlgorithms ssh-mldsa44-ed25519,${pubkey}")
      configfiles=$(echo "$userconfig" | /usr/bin/awk '/Reading configuration data/ {print $NF}'| /usr/bin/tr -d '\r')
      configarray=( ${(f)configfiles} )
      if ! echo $userconfig | /usr/bin/grep -q -i "$ssh_config" 2>/dev/null; then
        for c in $configarray; do
          if [[ "$c" == "/etc/ssh/crypto.conf" ]]; then
            continue
          fi

          if [[ "$c" =~ ".ssh/config" ]]; then
            if /usr/bin/grep -qEi "^[[:space:]]*$ssh_setting" "$c" 2> /dev/null; then
              home=$(/usr/bin/dscl . read /Users/$u NFSHomeDirectory | /usr/bin/awk '{print $2}')
              old_file=$(cat "$home/.ssh/config")

              printf '%s\n' "$ssh_config" > "$home/.ssh/config"
              printf '%s\n' "$old_file" >> "$home/.ssh/config"
              break
            fi
          fi
          /usr/bin/sudo -u $u /usr/bin/grep -qEi "^[[:space:]]*$ssh_setting" "$c" && /usr/bin/sed -i "" "s/^[[:space:]]*$ssh_setting.*/${ssh_config}/I" "$c"
        done
      fi
  done
else
  echo "openSSH does not support mldsa44-ed25519, you must upgrade to OpenSSH 10.6p1 or later (which is included in macOS Golden Gate 27.3 or later) to support the hybrid Post Quantum Cryptographic (PQC) PubkeyAcceptedAlgorithms."
fi
```

# macOS Security Compliance Project: Set SSH Active Server Alive Maximum to $ODV

SSH _MUST_ be configured with an Active Server Alive Maximum Count set to $ODV. Terminating an idle session within a short time period reduces the window of opportunity for unauthorized personnel to take control of a management session enabled on the console or console port that has been left unattended. In addition, quickly terminating an idle session or an incomplete login attempt will also free up resources committed by the managed network element.

NOTE: /etc/ssh/ssh_config will be automatically modified to its original state following any update or major upgrade to the operating system.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

## Check

```
ret="pass"
for u in $(/usr/bin/dscl . -list /Users UniqueID | /usr/bin/awk '$2 > 500 {print $1}'); do
  sshCheck=$(/usr/bin/sudo -u $u /usr/bin/ssh -tt -G . | /usr/bin/tr -d '\r' | /usr/bin/grep -F -x -i -c "serveralivecountmax $ODV")
  if [[ "$sshCheck" == "0" ]]; then
    ret="fail"
    break
  fi
done
/bin/echo $ret
```

## Fix

```
include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/ssh_config | /usr/bin/tr -d '*')

ssh_config=("ServerAliveCountMax $ODV")

ssh_setting=$(echo $ssh_config | /usr/bin/cut -d " " -f1)
/usr/bin/grep -qEi "^$ssh_setting" "${include_dir}01-mscp-ssh.conf" && /usr/bin/sed -i "" "s/^$ssh_setting.*/${ssh_config}/" "${include_dir}01-mscp-ssh.conf" || echo "$ssh_config" >> "${include_dir}01-mscp-ssh.conf"

for u in $(/usr/bin/dscl . list /users shell | /usr/bin/egrep -v '(^_)|(root)|(/usr/bin/false)' | /usr/bin/awk '{print $1}'); do
  user_home=$(/usr/bin/dscl . -read "/Users/$u" NFSHomeDirectory | /usr/bin/cut -d " " -f2-)
  user_ssh_config="$user_home/.ssh/config"
  config=$(/usr/bin/sudo -u "$u" /usr/bin/ssh -tt -Gv . 2>&1)
  configfiles=$(echo "$config" | /usr/bin/awk '/Reading configuration data/ {print $NF}'| /usr/bin/tr -d '\r')
  configarray=( ${(f)configfiles} )
  if ! echo $config | /usr/bin/grep -q -i "$ssh_config" ; then
    for c in $configarray; do
      if [[ "$c" == "/etc/ssh/crypto.conf" ]]; then
        continue
      fi

      /usr/bin/sudo -u "$u" /usr/bin/grep -qEi "^$ssh_setting" "$c" && /usr/bin/sudo -u "$u" /usr/bin/sed -i "" "s/^$ssh_setting.*/${ssh_config}/I" "$c"
      if [[ "$c" =~ ".ssh/config" ]]; then
        if /usr/bin/sudo -u "$u" /usr/bin/grep -qEi "$ssh_setting" "$c" 2> /dev/null; then
          if old_file=$(/usr/bin/sudo -u "$u" /bin/cat "$user_ssh_config"); then
            {
              echo "$ssh_config"
              echo "$old_file"
            } | /usr/bin/sudo -u "$u" /usr/bin/tee "$user_ssh_config" > /dev/null
          fi
        fi
      fi
    done
  fi
done
```

# macOS Security Compliance Project: Configure SSH ServerAliveInterval option set to $ODV

SSH _MUST_ be configured with an Active Server Alive Maximum Count set to $ODV.

Setting the Active Server Alive Maximum Count to $ODV will log users out after a $ODV seconds interval of inactivity.

NOTE: /etc/ssh/ssh_config will be automatically modified to its original state following any update or major upgrade to the operating system.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

## Check

```
ret="pass"
for u in $(/usr/bin/dscl . -list /Users UniqueID | /usr/bin/awk '$2 > 500 {print $1}'); do
  sshCheck=$(/usr/bin/sudo -u $u /usr/bin/ssh -tt -G . | /usr/bin/tr -d '\r' | /usr/bin/grep -F -x -i -c "serveraliveinterval $ODV")
  if [[ "$sshCheck" == "0" ]]; then
    ret="fail"
    break
  fi
done
/bin/echo $ret
```

## Fix

```
include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/ssh_config | /usr/bin/tr -d '*')

ssh_config_string=("ServerAliveInterval $ODV")
for ssh_config in $ssh_config_string; do
  ssh_setting=$(echo $ssh_config | /usr/bin/cut -d " " -f1)
  /usr/bin/grep -qEi "^$ssh_setting" "${include_dir}01-mscp-ssh.conf" && /usr/bin/sed -i "" "s/^$ssh_setting.*/${ssh_config}/" "${include_dir}01-mscp-ssh.conf" || echo "$ssh_config" >> "${include_dir}01-mscp-ssh.conf"
  for u in $(/usr/bin/dscl . list /users shell | /usr/bin/egrep -v '(^_)|(root)|(/usr/bin/false)' | /usr/bin/awk '{print $1}'); do
    user_home=$(/usr/bin/dscl . -read "/Users/$u" NFSHomeDirectory | /usr/bin/cut -d " " -f2-)
    user_ssh_config="$user_home/.ssh/config"
    config=$(/usr/bin/sudo -u "$u" /usr/bin/ssh -tt -Gv . 2>&1)
    configfiles=$(echo "$config" | /usr/bin/awk '/Reading configuration data/ {print $NF}'| /usr/bin/tr -d '\r')
    configarray=( ${(f)configfiles} )
    if ! echo $config | /usr/bin/grep -q -i "$ssh_config" ; then
      for c in $configarray; do
        if [[ "$c" == "/etc/ssh/crypto.conf" ]]; then
          continue
        fi

        /usr/bin/sudo -u "$u" /usr/bin/grep -qEi "^$ssh_setting" "$c" && /usr/bin/sudo -u "$u" /usr/bin/sed -i "" "s/^$ssh_setting.*/${ssh_config}/I" "$c"
        if [[ "$c" =~ ".ssh/config" ]]; then
          if /usr/bin/sudo -u "$u" /usr/bin/grep -qEi "$ssh_setting" "$c" 2> /dev/null; then
            if old_file=$(/usr/bin/sudo -u "$u" /bin/cat "$user_ssh_config"); then
              {
                echo "$ssh_config"
                echo "$old_file"
              } | /usr/bin/sudo -u "$u" /usr/bin/tee "$user_ssh_config" > /dev/null
            fi
          fi
        fi
      done
    fi
  done
done
```

# macOS Security Compliance Project: Configure SSHD All Inactive Channel Timeout to $ODV

If SSHD is enabled it _MUST_ be configured with session,agent-connection,direct-tcpip, direct-streamlocal@openssh.com,forwarded-tcpip, forwarded-streamlocal@openssh.com, tun-connection, x11-connection ChannelTimeout set to $ODV.

This will set the time out any inactive channel connection.

NOTE: /etc/ssh/sshd_config will be automatically modified to its original state following any update or major upgrade to the operating system.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

## Check

```
/usr/sbin/sshd -G | /usr/bin/awk -F "=" 'tolower($0) ~ /channeltimeout */{print $2}'
```

## Fix

```
include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')

if [[ -z $include_dir ]]; then
  /usr/bin/sed -i.bk "1s/.*/Include \/etc\/ssh\/sshd_config.d\/\*/" /etc/ssh/sshd_config
fi

/usr/bin/grep -qxF 'channeltimeout *=$ODV' "${include_dir}01-mscp-sshd.conf" 2>/dev/null || echo "channeltimeout *=$ODV" >> "${include_dir}01-mscp-sshd.conf"

for file in $(ls ${include_dir}); do
  if [[ "$file" == "100-macos.conf" ]]; then
      continue
  fi
  if [[ "$file" == "01-mscp-sshd.conf" ]]; then
      break
  fi
  /bin/mv ${include_dir}${file} ${include_dir}20-${file}
done
```

# macOS Security Compliance Project: Configure SSHD ClientAliveCountMax to $ODV

If SSHD is enabled it _MUST_ be configured with the Client Alive Maximum Count set to $ODV.

This will set the number of client alive messages which may be sent without the SSH server receiving any messages back from the client.  If this threshold is reached while client alive messages are being sent, the SSH server will disconnect the client, terminating the session.  The client alive messages are sent through the encrypted channel and therefore will not be spoofable.  The client alive mechanism is valuable when the client or server depend on knowing when a connection has become unresponsive.

NOTE: This setting is not intended to manage idle user sessions where there is no input from the client. Its purpose is to monitor for interruptions in network connectivity and force the session to terminate after the connection appears to be broken.

NOTE: /etc/ssh/sshd_config will be automatically modified to its original state following any update or major upgrade to the operating system.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

## Check

```
/usr/sbin/sshd -G | /usr/bin/awk 'tolower($0) ~ /clientalivecountmax/{print $2}'
```

## Fix

```
include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')

if [[ -z $include_dir ]]; then
  /usr/bin/sed -i.bk "1s/.*/Include \/etc\/ssh\/sshd_config.d\/\*/" /etc/ssh/sshd_config
fi

/usr/bin/grep -qxF 'clientalivecountmax $ODV' "${include_dir}01-mscp-sshd.conf" 2>/dev/null || echo "clientalivecountmax $ODV" >> "${include_dir}01-mscp-sshd.conf"

for file in $(ls ${include_dir}); do
  if [[ "$file" == "100-macos.conf" ]]; then
      continue
  fi
  if [[ "$file" == "01-mscp-sshd.conf" ]]; then
      break
  fi
  /bin/mv ${include_dir}${file} ${include_dir}20-${file}
done
```

# macOS Security Compliance Project: Configure SSHD ClientAliveInterval to $ODV

If SSHD is enabled then it _MUST_ be configured with the Client Alive Interval set to $ODV.

Sets a timeout interval in seconds after which if no data has been received from the client, sshd(8) will send a message through the encrypted channel to request a response from the client.

This setting works in conjunction with ClientAliveCountMax to determine the termination of the connection after the threshold has been reached.

NOTE: This setting is not intended to manage idle user sessions where there is no input from the client. Its purpose is to monitor for interruptions in network connectivity and force the session to terminate after the connection appears to be broken.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration. Previous versions of macOS would revert /etc/ssh/sshd_config to its original state following any update or major upgrade to the operating system.

## Check

```
/usr/sbin/sshd -G | /usr/bin/awk 'tolower($0) ~ /clientaliveinterval/{print $2}'
```

## Fix

```
include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')

if [[ -z $include_dir ]]; then
  /usr/bin/sed -i.bk "1s/.*/Include \/etc\/ssh\/sshd_config.d\/\*/" /etc/ssh/sshd_config
fi

/usr/bin/grep -qxF 'clientaliveinterval $ODV' "${include_dir}01-mscp-sshd.conf" 2>/dev/null || echo "clientaliveinterval $ODV" >> "${include_dir}01-mscp-sshd.conf"

for file in $(ls ${include_dir}); do
  if [[ "$file" == "100-macos.conf" ]]; then
      continue
  fi
  if [[ "$file" == "01-mscp-sshd.conf" ]]; then
      break
  fi
  /bin/mv ${include_dir}${file} ${include_dir}20-${file}
done
```

# macOS Security Compliance Project: Limit SSHD to FIPS Compliant Connections

If SSHD is enabled then it _MUST_ be configured to limit the Ciphers, HostbasedAcceptedAlgorithms, HostKeyAlgorithms, KexAlgorithms, MACs, PubkeyAcceptedAlgorithms, CASignatureAlgorithms to algorithms that are FIPS 140 validated.

FIPS 140-3 is the current standard for validating that mechanisms used to access cryptographic modules utilize authentication that meet federal requirements.

Operating systems utilizing encryption _MUST_ use FIPS validated mechanisms for authenticating to cryptographic modules.

NOTE: For more information on FIPS compliance with the version of SSHD included in the macOS, the manual page apple_ssh_and_fips has additional information.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

## Check

```
fips_sshd_config=("Ciphers aes128-gcm@openssh.com" "HostbasedAcceptedAlgorithms ecdsa-sha2-nistp256,ecdsa-sha2-nistp256-cert-v01@openssh.com" "HostKeyAlgorithms ecdsa-sha2-nistp256-cert-v01@openssh.com,sk-ecdsa-sha2-nistp256-cert-v01@openssh.com,ecdsa-sha2-nistp256,sk-ecdsa-sha2-nistp256@openssh.com" "KexAlgorithms ecdh-sha2-nistp256" "MACs hmac-sha2-256-etm@openssh.com,hmac-sha2-256" "PubkeyAcceptedAlgorithms ecdsa-sha2-nistp256,ecdsa-sha2-nistp256-cert-v01@openssh.com,sk-ecdsa-sha2-nistp256-cert-v01@openssh.com" "CASignatureAlgorithms ecdsa-sha2-nistp256,sk-ecdsa-sha2-nistp256@openssh.com")
total=0
for config in $fips_sshd_config; do
  total=$(expr $(/usr/sbin/sshd -G | /usr/bin/grep -i -c "$config") + $total)
done

echo $total
```

## Fix

```
if [ -f /etc/ssh/crypto.conf ] && /usr/bin/grep -q "Include /etc/ssh/crypto.conf" /etc/ssh/sshd_config.d/100-macos.conf 2>/dev/null; then
  /bin/ln -fs /etc/ssh/crypto/fips.conf /etc/ssh/crypto.conf
fi

include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')

if [[ -z $include_dir ]]; then
  /usr/bin/sed -i.bk "1s/.*/Include \/etc\/ssh\/sshd_config.d\/\*/" /etc/ssh/sshd_config
fi

fips_sshd_config=("Ciphers aes128-gcm@openssh.com" "HostbasedAcceptedAlgorithms ecdsa-sha2-nistp256,ecdsa-sha2-nistp256-cert-v01@openssh.com" "HostKeyAlgorithms ecdsa-sha2-nistp256-cert-v01@openssh.com,sk-ecdsa-sha2-nistp256-cert-v01@openssh.com,ecdsa-sha2-nistp256,sk-ecdsa-sha2-nistp256@openssh.com" "KexAlgorithms ecdh-sha2-nistp256" "MACs hmac-sha2-256-etm@openssh.com,hmac-sha2-256" "PubkeyAcceptedAlgorithms ecdsa-sha2-nistp256,ecdsa-sha2-nistp256-cert-v01@openssh.com,sk-ecdsa-sha2-nistp256-cert-v01@openssh.com" "CASignatureAlgorithms ecdsa-sha2-nistp256,sk-ecdsa-sha2-nistp256@openssh.com")
sshd_config=$(/usr/sbin/sshd -G)
for config in $fips_sshd_config; do
  if ! echo $sshd_config | /usr/bin/grep -q -i "$config" 2>/dev/null; then
    /usr/bin/grep -qxF "$config" "${include_dir}01-mscp-sshd.conf" 2>/dev/null || echo "$config" >> "${include_dir}01-mscp-sshd.conf"
  fi
done

for file in $(ls ${include_dir}); do
  if [[ "$file" == "100-macos.conf" ]]; then
      continue
  fi
  if [[ "$file" == "01-mscp-sshd.conf" ]]; then
      break
  fi
  /bin/mv ${include_dir}${file} ${include_dir}20-${file}
done
```

# macOS Security Compliance Project: Set Login Grace Time to $ODV

If SSHD is enabled then it _MUST_ be configured to wait only $ODV seconds before timing out logon attempts.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

## Check

```
/usr/sbin/sshd -G | /usr/bin/awk 'tolower($0) ~ /logingracetime/{print $2}'
```

## Fix

```
include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')

if [[ -z $include_dir ]]; then
  /usr/bin/sed -i.bk "1s/.*/Include \/etc\/ssh\/sshd_config.d\/\*/" /etc/ssh/sshd_config
fi

/usr/bin/grep -qxF 'logingracetime $ODV' "${include_dir}01-mscp-sshd.conf" 2>/dev/null || echo "logingracetime $ODV" >> "${include_dir}01-mscp-sshd.conf"

for file in $(ls ${include_dir}); do
  if [[ "$file" == "100-macos.conf" ]]; then
      continue
  fi
  if [[ "$file" == "01-mscp-sshd.conf" ]]; then
      break
  fi
  /bin/mv ${include_dir}${file} ${include_dir}20-${file}
done
```

# macOS Security Compliance Project: Configure SSHD PerSourcePenalties

If SSHD is enabled then it _MUST_ be configured with the Per Source Penalties configured.

Per Source Penalties controls penalties for various conditions that may represent attacks on sshd.

Penalties are enabled by default.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

## Check

```
/usr/sbin/sshd -G 2>/dev/null | /usr/bin/awk 'tolower($1) == "persourcepenalties" {if (tolower($2) == "no") print "no"; else print "yes"}'
```

## Fix

```
include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')

if [[ -z $include_dir ]]; then
  /usr/bin/sed -i.bk "1s/.*/Include \/etc\/ssh\/sshd_config.d\/\*/" /etc/ssh/sshd_config
fi

/usr/bin/grep -qxF 'persourcepenalties yes' "${include_dir}01-mscp-sshd.conf" 2>/dev/null || echo "persourcepenalties yes" >> "${include_dir}01-mscp-sshd.conf"

for file in $(ls ${include_dir}); do
  if [[ "$file" == "100-macos.conf" ]]; then
      continue
  fi
  if [[ "$file" == "01-mscp-sshd.conf" ]]; then
      break
  fi
  /bin/mv ${include_dir}${file} ${include_dir}20-${file}
done
```

# macOS Security Compliance Project: Disable Root Login for SSH

If SSH is enabled to assure individual accountability and prevent unauthorized access, logging in as root via SSH _MUST_ be disabled.

The macOS system _MUST_ require individuals to be authenticated with an individual authenticator prior to using a group authenticator, and administrator users _MUST_ never log in directly as root.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

## Check

```
/usr/sbin/sshd -G | /usr/bin/awk 'tolower($0) ~ /permitrootlogin/{print $2}'
```

## Fix

```
include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')

if [[ -z $include_dir ]]; then
  /usr/bin/sed -i.bk "1s/.*/Include \/etc\/ssh\/sshd_config.d\/\*/" /etc/ssh/sshd_config
fi

/usr/bin/grep -qxF 'permitrootlogin no' "${include_dir}01-mscp-sshd.conf" 2>/dev/null || echo "permitrootlogin no" >> "${include_dir}01-mscp-sshd.conf"

for file in $(ls ${include_dir}); do
  if [[ "$file" == "100-macos.conf" ]]; then
      continue
  fi
  if [[ "$file" == "01-mscp-sshd.conf" ]]; then
      break
  fi
  /bin/mv ${include_dir}${file} ${include_dir}20-${file}
done
```

# macOS Security Compliance Project: Configure SSHD for Post Quantum Cryptographic HostKeyAlgorithms.

If SSHD is enabled then it _MUST_ be configured for a hybrid Post Quantum Cryptographic (PQC) HostKeyAlgorithms.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

IMPORTANT: The SSH configuration requires openSSH 10.6p1 or higher to support the hybrid Post Quantum Cryptographic (PQC) HostKeyAlgorithms which is included in macOS Golden Gate 27.3.

## Check

```
/usr/sbin/sshd -G | /usr/bin/awk 'tolower($1)=="hostkeyalgorithms"{print $2}' | /usr/bin/grep -c -E '^ssh-mldsa44-ed25519(,|$)'
```

## Fix

```
if /usr/bin/ssh -Q key | /usr/bin/grep -qx 'ssh-mldsa44-ed25519'; then
  include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')

  if [[ -z $include_dir ]]; then
    /usr/bin/sed -i.bk "1s/.*/Include \/etc\/ssh\/sshd_config.d\/\*/" /etc/ssh/sshd_config
    include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')
  fi

  sshd_config_hostkey="$(/usr/sbin/sshd -G | /usr/bin/awk '/HostKeyAlgorithms/{print $2}')"
  if [[ "$sshd_config_hostkey" != "ssh-mldsa44-ed25519"* ]]; then
    if /usr/bin/grep -qi '^[[:space:]]*HostKeyAlgorithms[[:space:]]' "${include_dir}01-mscp-sshd.conf" 2>/dev/null; then
      /usr/bin/sed -i '' -E '/^[[:space:]]*HostKeyAlgorithms[[:space:]]/I s/^([[:space:]]*HostKeyAlgorithms[[:space:]]+)/\1ssh-mldsa44-ed25519,/' "${include_dir}01-mscp-sshd.conf"
    else
      echo "HostKeyAlgorithms ssh-mldsa44-ed25519,$sshd_config_hostkey" >> "${include_dir}01-mscp-sshd.conf"
    fi
  fi

  for file in $(ls ${include_dir}); do
    if [[ "$file" == "100-macos.conf" ]]; then
        continue
    fi
    if [[ "$file" == "01-mscp-sshd.conf" ]]; then
        break
    fi
    /bin/mv ${include_dir}${file} ${include_dir}20-${file}
  done

  if /usr/sbin/sshd -G | /usr/bin/grep -qi "HostKey /etc/ssh/ssh_host_mldsa44_ed25519_key"; then
    if [[ ! -f /etc/ssh/ssh_host_mldsa44_ed25519_key ]]; then
      /usr/bin/ssh-keygen -q -N "" -t mldsa44-ed25519 -f /etc/ssh/ssh_host_mldsa44_ed25519_key
    fi
  fi
else
  echo "openSSH does not support mldsa44-ed25519, you must upgrade to OpenSSH 10.6p1 or later (which is included in macOS Golden Gate 27.3 or later) to support the hybrid Post Quantum Cryptographic (PQC) HostKeyAlgorithms."
fi
```

# macOS Security Compliance Project: Configure SSHD for Post Quantum Cryptographic Key Exchange.

If SSHD is enabled then it _MUST_ be configured for a hybrid Post Quantum Cryptographic (PQC) key exchange.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

## Check

```
/usr/sbin/sshd -G | /usr/bin/awk 'tolower($1)=="kexalgorithms"{print $2}' | /usr/bin/grep -i -c -E '^mlkem768x25519-sha256,sntrup761x25519-sha512(,|$)'
```

## Fix

```
include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')

if [[ -z $include_dir ]]; then
  /usr/bin/sed -i.bk "1s/.*/Include \/etc\/ssh\/sshd_config.d\/\*/" /etc/ssh/sshd_config
  include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')
fi

sshd_config_kex="$(/usr/sbin/sshd -G | /usr/bin/awk 'tolower($1)=="kexalgorithms"{print $2}')"
if [[ "$sshd_config_kex" != "mlkem768x25519-sha256"* ]]; then
  if /usr/bin/grep -qi '^[[:space:]]*KexAlgorithms[[:space:]]' "${include_dir}01-mscp-sshd.conf"; then
    /usr/bin/sed -i '' -E '/^[[:space:]]*KexAlgorithms[[:space:]]/I s/^([[:space:]]*KexAlgorithms[[:space:]]+)/\1mlkem768x25519-sha256,sntrup761x25519-sha512,/' "${include_dir}01-mscp-sshd.conf"
  else
    echo "kexalgorithms mlkem768x25519-sha256,sntrup761x25519-sha512,${sshd_config_kex}" >> "${include_dir}01-mscp-sshd.conf"
  fi
fi

for file in $(ls ${include_dir}); do
  if [[ "$file" == "100-macos.conf" ]]; then
      continue
  fi
  if [[ "$file" == "01-mscp-sshd.conf" ]]; then
      break
  fi
  /bin/mv ${include_dir}${file} ${include_dir}20-${file}
done
```

# macOS Security Compliance Project: Configure SSHD for Post Quantum Cryptographic PubkeyAcceptedAlgorithms.

If SSHD is enabled then it _MUST_ be configured for a hybrid Post Quantum Cryptographic (PQC) PubkeyAcceptedAlgorithms.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

## Check

```
/usr/sbin/sshd -G | /usr/bin/awk 'tolower($1)=="pubkeyacceptedalgorithms"{print $2}' | /usr/bin/grep -c -E '^ssh-mldsa44-ed25519(,|$)'
```

## Fix

```
if /usr/bin/ssh -Q key | /usr/bin/grep -qx 'ssh-mldsa44-ed25519'; then

  include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')

  if [[ -z $include_dir ]]; then
    /usr/bin/sed -i.bk "1s/.*/Include \/etc\/ssh\/sshd_config.d\/\*/" /etc/ssh/sshd_config
    include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')
  fi

  sshd_config_pubkeyaccepted="$(/usr/sbin/sshd -G | /usr/bin/awk '/PubkeyAcceptedAlgorithms/{print $2}')"
  if [[ "$sshd_config_pubkeyaccepted" != "ssh-mldsa44-ed25519"* ]]; then
    if /usr/bin/grep -qi '^[[:space:]]*PubkeyAcceptedAlgorithms[[:space:]]' "${include_dir}01-mscp-sshd.conf"; then
      /usr/bin/sed -i '' -E '/^[[:space:]]*PubkeyAcceptedAlgorithms[[:space:]]/I s/^([[:space:]]*PubkeyAcceptedAlgorithms[[:space:]]+)/\1ssh-mldsa44-ed25519,/' "${include_dir}01-mscp-sshd.conf"
    else
      echo "PubkeyAcceptedAlgorithms ssh-mldsa44-ed25519,$sshd_config_pubkeyaccepted" >> "${include_dir}01-mscp-sshd.conf"
    fi
  fi

  for file in $(ls ${include_dir}); do
    if [[ "$file" == "100-macos.conf" ]]; then
        continue
    fi
    if [[ "$file" == "01-mscp-sshd.conf" ]]; then
        break
    fi
    /bin/mv ${include_dir}${file} ${include_dir}20-${file}
  done
else
    echo "openSSH does not support mldsa44-ed25519, you must upgrade to OpenSSH 10.6p1 or later (which is included in macOS Golden Gate 27.3 or later) to support the hybrid Post Quantum Cryptographic (PQC) PubkeyAcceptedAlgorithms."
fi
```

# macOS Security Compliance Project: Configure SSHD Unused Connection Timeout to $ODV

If SSHD is enabled it _MUST_ be configured with unused connection timeout set to $ODV.

This will set the time out when there are no open channels within an session.

NOTE: On macOS 15.2 and higher the SSH configuration can be reset to the macOS default by running /usr/libexec/reset-ssh-configuration.

## Check

```
/usr/sbin/sshd -G | /usr/bin/awk 'tolower($0) ~ /unusedconnectiontimeout/{print $2}'
```

## Fix

```
include_dir=$(/usr/bin/awk '/^Include/ {print $2}' /etc/ssh/sshd_config | /usr/bin/tr -d '*')

if [[ -z $include_dir ]]; then
  /usr/bin/sed -i.bk "1s/.*/Include \/etc\/ssh\/sshd_config.d\/\*/" /etc/ssh/sshd_config
fi

/usr/bin/grep -qxF 'unusedconnectiontimeout $ODV' "${include_dir}01-mscp-sshd.conf" 2>/dev/null || echo "unusedconnectiontimeout $ODV" >> "${include_dir}01-mscp-sshd.conf"

for file in $(ls ${include_dir}); do
  if [[ "$file" == "100-macos.conf" ]]; then
      continue
  fi
  if [[ "$file" == "01-mscp-sshd.conf" ]]; then
      break
  fi
  /bin/mv ${include_dir}${file} ${include_dir}20-${file}
done
```

# macOS Security Compliance Project: Encrypt Stored Passwords

The information system _IS_ configured to encrypt stored passwords.

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised.

link:https://developer.apple.com/documentation/opendirectory/kodattributetypeauthenticationauthority[]

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Configure Sudo To Log Events

Sudo _MUST_ be configured to log privilege escalation.

## Check

```
/usr/bin/sudo /usr/bin/sudo -V | /usr/bin/grep -c "Log when a command is allowed by sudoers"
```

## Fix

```
/usr/bin/find /etc/sudoers* -type f -exec sed -i '' '/^Defaults[[:blank:]]*\!log_allowed/s/^/# /' '{}' \;
/bin/echo "Defaults log_allowed" >> /etc/sudoers.d/mscp
```

# macOS Security Compliance Project: Configure Sudo Timeout Period to $ODV

The file /etc/sudoers _MUST_ include a timestamp_timeout of $ODV.

## Check

```
/usr/bin/sudo /usr/bin/sudo -V | /usr/bin/grep -c "Authentication timestamp timeout: $ODV.0 minutes"
```

## Fix

```
/usr/bin/find /etc/sudoers* -type f -exec sed -i '' '/timestamp_timeout/d' '{}' \;
/bin/echo "Defaults timestamp_timeout=$ODV" >> /etc/sudoers.d/mscp
```

# macOS Security Compliance Project: Configure Sudoers Timestamp Type

The file /etc/sudoers _MUST_ be configured to not include a timestamp_type of global or ppid and be configured for timestamp record types of tty.

This rule ensures that the "sudo" command will prompt for the administrator's password at least once in each newly opened terminal window. This prevents a malicious user from taking advantage of an unlocked computer or an abandoned logon session by bypassing the normal password prompt requirement.

## Check

```
/usr/bin/sudo /usr/bin/sudo -V | /usr/bin/awk -F": " '/Type of authentication timestamp record/{print $2}'
```

## Fix

```
/usr/bin/find /etc/sudoers* -type f -exec sed -i '' '/timestamp_type/d; /!tty_tickets/d' '{}' \;
```

# macOS Security Compliance Project: The macOS Version Must Be Supported by the Vendor

Unsupported software and systems should not be used because fixes to newly identified bugs will not be implemented by the vendor. The lack of support can result in potential vulnerabilities.

Software and systems at unsupported servicing levels or releases will not receive security updates for new vulnerabilities, which leaves them subject to exploitation.

When maintenance updates and patches are no longer available, software is no longer considered supported and should be upgraded or decommissioned.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Ensure System Volume is Read Only

The System volume _MUST_ be mounted as read-only in order to ensure that configurations critical to the integrity of the macOS have not been compromised. System Integrity Protection (SIP) will prevent the system volume from being mounted as writable.

NOTE: The system volume is read only by default in macOS.

## Check

```
/usr/sbin/system_profiler SPStorageDataType | /usr/bin/awk '/Mount Point: \/$/{x=NR+2}(NR==x){print $2}'
```

# macOS Security Compliance Project: Ensure Appropriate Permissions Are Enabled for System Wide Applications

Applications in the System Applications Directory (/Applications) _MUST_ not be world-writable.

## Check

```
/usr/bin/find /Applications -iname "*\.app" -type d -perm -2 -ls | /usr/bin/wc -l | /usr/bin/xargs
```

## Fix

```
IFS=$'\n'
for apps in $( /usr/bin/find /Applications -iname "*\.app" -type d -perm -2 ); do
  /bin/chmod -R o-w "$apps"
done
```

# macOS Security Compliance Project: Ensure Secure Keyboard Entry Terminal.app is Enabled

Secure keyboard entry _MUST_ be enabled in Terminal.app.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.Terminal')\
.objectForKey('SecureKeyboardEntry').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - SecureKeyboardEntry: true
  PayloadType: com.apple.Terminal
```

# macOS Security Compliance Project: Terminate all sessions and network connections when maintenance is completed

Terminates session and network connections when non-local maintenance is completed.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Disable Trivial File Transfer Protocol Service

If the system does not require Trivial File Transfer Protocol (TFTP), support it is non-essential and _MUST_ be disabled.

The information system _MUST_ be configured to provide only essential capabilities. Disabling TFTP helps prevent the unauthorized connection of devices and the unauthorized transfer of information.

NOTE: TFTP service is disabled at startup by default macOS.

## Check

```
result="FAIL"
enabled=$(/bin/launchctl print-disabled system | /usr/bin/grep '"com.apple.tftpd" => enabled')
running=$(/bin/launchctl print system/com.apple.tftpd 2>/dev/null)

if [[ -z "$running" ]] && [[ -z "$enabled" ]]; then
  result="PASS"
elif [[ -n "$running" ]]; then
  result="${result}  RUNNING"
elif [[ -n "$enabled" ]]; then
  result="${result}  ENABLED"
fi
echo $result
```

## Fix

```
/bin/launchctl disable system/com.apple.tftpd
```

# macOS Security Compliance Project: Enable Time Synchronization Daemon

The macOS time synchronization daemon (timed) _MUST_ be enabled for proper time synchronization to an authorized time server.

NOTE: The time synchronization daemon is enabled by default on macOS.

## Check

```
/bin/launchctl print system | /usr/bin/grep -c -E '\tcom.apple.timed'
```

## Fix

```
/bin/launchctl load -w /System/Library/LaunchDaemons/com.apple.timed.plist
```

# macOS Security Compliance Project: Disable TouchID Prompt during Setup Assistant

The prompt for TouchID during Setup Assistant _MUST_ be disabled.

macOS prompts new users through enabling TouchID during Setup Assistant; this is not essential and, therefore, _MUST_ be disabled to prevent against the risk of individuals electing to enable TouchID to override organization-wide settings.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.SetupAssistant.managed"); (ObjC.unwrap(s.objectForKey("SkipSetupItems").containsObject("Biometric")) == true && s.objectIsForcedForKey("SkipSetupItems")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - SkipSetupItems:
    - Biometric
  PayloadType: com.apple.SetupAssistant.managed
```

# macOS Security Compliance Project: Uniquely Identify Users and Processes

The macOS is a UNIX 03-compliant operating system. The system uniquely identifies and authenticates organizational users or processes.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Disable Login to Other User's Active and Locked Sessions

The ability to log in to another user's active or locked session _MUST_ be disabled.

macOS has a privilege that can be granted to any user that will allow that user to unlock active user's sessions. Disabling the admins and/or user's ability to log into another user's active and locked session prevents unauthorized persons from viewing potentially sensitive and/or personal information.

NOTE: Configuring this setting will change the user experience and disable TouchID from unlocking the screensaver. A configuration profile will be generated to include the setting that restores the expected behavior. You can also apply the settings using `/usr/bin/sudo /usr/bin/defaults write /Library/Preferences/com.apple.loginwindow screenUnlockMode -int 1`.

WARNING: Do not apply this rule if your organization uses smartcards and Platform Single Sign-On (PSSO).

## Check

```
RESULT="FAIL"
SS_RULE=$(/usr/bin/security -q authorizationdb read system.login.screensaver  2>&1 | /usr/bin/xmllint --xpath "//dict/key[.='rule']/following-sibling::array[1]/string/text()" -)

if [[ "${SS_RULE}" == "$ODV" ]]; then
    RESULT="PASS"
else
    PSSO_CHECK=$(/usr/bin/security -q authorizationdb read "$SS_RULE"  2>&1 | /usr/bin/xmllint --xpath '//key[.="rule"]/following-sibling::array[1]/string/text()' -)
    if /usr/bin/grep -Fxq "$ODV" <<<"$PSSO_CHECK"; then
        RESULT="PASS"
    fi
fi

echo $RESULT
```

## Fix

```
SS_RULE=$(/usr/bin/security -q authorizationdb read system.login.screensaver 2>&1 | /usr/bin/xmllint --xpath "//dict/key[.='rule']/following-sibling::array[1]/string/text()" -)
if [[ "$SS_RULE" == *psso* ]]; then
    tmpdir=$(/usr/bin/mktemp -d) || return 1
    /bin/chmod 700 "$tmpdir"
    /usr/bin/security -q authorizationdb read psso-screensaver > "$tmpdir/psso-screensaver-mscp.plist"
    /usr/bin/sed -i '' 's/<string>authenticate-session-owner-or-admin<\/string>/<string>$ODV<\/string>/' "$tmpdir/psso-screensaver-mscp.plist"
    /usr/bin/security -q authorizationdb write psso-screensaver-mscp < "$tmpdir/psso-screensaver-mscp.plist"
    /usr/bin/security -q authorizationdb write system.login.screensaver psso-screensaver-mscp 2>&1
    /bin/rm -rf "$tmpdir"
else
    /usr/bin/security -q authorizationdb write system.login.screensaver "$ODV" 2>&1
fi
```

## Configuration profile

```
- PayloadContent:
  - screenUnlockMode: 1
  PayloadType: com.apple.loginwindow
```

# macOS Security Compliance Project: Prohibit User Installation of Software into /Users/

Users _MUST_ not be allowed to install software.

Allowing regular users to install software, without explicit privileges, presents the risk of untested and potentially malicious software being installed on the system. Explicit privileges (escalated or administrative privileges) provide the regular user with explicit capabilities and control that exceeds the rights of a regular user.

On macOS, restrict users from installing and running software from the /Users/ folder.

[IMPORTANT]
====
For macOS, Apple has deprecated the use of link:https://github.com/apple/device-management/blob/eb51fb0cb9626cac4717858556912c257a734ce0/mdm/profiles/com.apple.applicationaccess.new.yaml#L67-L70[application restriction controls], using these controls may not work as expected. Third party software may be required to fulfill the compliance requirements.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
function run() {
  let pref1 = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.applicationaccess.new')\
  .objectForKey('familyControlsEnabled'))
  let pathlist = $.NSUserDefaults.alloc.initWithSuiteName('com.apple.applicationaccess.new')\
  .objectForKey('pathBlackList').js
  for ( let app in pathlist ) {
      if ( ObjC.unwrap(pathlist[app]) == "/Users/" && pref1 == true ){
          return("true")
      }
  }
  return("false")
  }
EOS
```

## Configuration profile

```
- PayloadContent:
  - familyControlsEnabled: true
  - pathBlackList:
    - /Users/
  PayloadType: com.apple.applicationaccess.new
```

# macOS Security Compliance Project: Disable Unix-to-Unix Copy Protocol Service

The system _MUST_ not have the Unix-to-Unix Copy Protocol (UUCP) service active.

UUCP, a set of programs that enable the sending of files between different UNIX systems as well as sending commands to be executed on another system, is not essential and _MUST_ be disabled in order to prevent the unauthorized connection of devices, transfer of information, and tunneling.

NOTE: UUCP service is disabled at startup by default macOS.

## Check

```
result="FAIL"
enabled=$(/bin/launchctl print-disabled system | /usr/bin/grep '"com.apple.uucp" => enabled')
running=$(/bin/launchctl print system/com.apple.uucp 2>/dev/null)

if [[ -z "$running" ]] && [[ -z "$enabled" ]]; then
  result="PASS"
elif [[ -n "$running" ]]; then
  result="${result}  RUNNING"
elif [[ -n "$enabled" ]]; then
  result="${result}  ENABLED"
fi
echo $result
```

## Fix

```
/bin/launchctl disable system/com.apple.uucp
```

# macOS Security Compliance Project: Verify remote disconnection of sessions

The information system implements remote disconnect verification at the termination of non-local maintenance and diagnostic sessions.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Disable Apple Intelligence Visual Intelligence

Apple Intelligence Features such as Visual Intelligence that use off device AI _MUST_ be disabled.

Apple Intelligence sends data to off device infrastructure, Private Cloud Compute (PCC), that is not directly controlled by the organization. Therefore, Apple Intelligence features that rely on off device processing _MUST_ be disabled unless explicitly approved by the organization.

This requirement helps ensure that organizational data is managed in accordance with established security, privacy, access-control, and data governance requirements.

[NOTE]
====
The reviewer MUST manually verify that the Declarative Device Management (DDM) configuration has been applied to the system.

To verify the declaration: Open System Settings, click on General. Scroll down and click on Device Management. Double click on the MDM enrollment profile to examine it. Scroll down to Device Declarations within that window and verify the setting has been applied.
====

[NOTE]
====
Disabling Siri or Siri AI also disables the use of Visual Intelligence and other Apple Intelligence features that use Siri or Siri AI.
====

# macOS Security Compliance Project: Ensure No World Writable Files Exist in the Library Folder

Folders in /System/Volumes/Data/Library _MUST_ not be world-writable.

NOTE: Some vendors are known to create world-writable folders to the System Library folder. You may need to add more exclusions to this check and fix to match your environment.

## Check

```
/usr/bin/find /Library -type d -perm -002 ! -perm -1000 ! -xattrname com.apple.rootless 2>/dev/null | /usr/bin/grep -vE "/Library/AppStore" | /usr/bin/wc -l | /usr/bin/xargs
```

## Fix

```
IFS=$'\n'
for libPermissions in $(/usr/bin/find /Library -type d -perm -002 ! -perm -1000 ! -xattrname com.apple.rootless 2>/dev/null); do
  /bin/chmod -R o-w "$libPermissions"
done
```

# macOS Security Compliance Project: Ensure No World Writable Files Exist in the System Folder

Folders in /System/Volumes/Data/System _MUST_ not be world-writable.

## Check

```
/usr/bin/find /System/Volumes/Data/System -type d -perm -2 -ls | /usr/bin/grep -vE "downloadDir|locks" | /usr/bin/wc -l | /usr/bin/xargs
```

## Fix

```
IFS=$'\n'
for sysPermissions in $( /usr/bin/find /System/Volumes/Data/System -type d -perm -2 | /usr/bin/grep -vE "downloadDir|locks" ); do
  /bin/chmod -R o-w "$sysPermissions"
done
```

# macOS Security Compliance Project: Disable Apple Intelligence Writing Tools

Apple Intelligence features such as writing tools that use off device AI _MUST_ be disabled.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowWritingTools")) == false && s.objectIsForcedForKey("allowWritingTools")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowWritingTools: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Require a Minimum of Fifty Percent Character Change in New Passwords

The macOS should be configured to require users to change at least 50% of the characters when setting a new password.

If the operating system allows users to consecutively reuse extensive portions of passwords, this increases the window of opportunity for a malicious user to guess the password. The number of changed characters refers to the number of changes required with respect to the total number of positions in the current password. In other words, characters may be the same within the two passwords; however, the positions of the like characters must be different.

To enforce a 50% character change when new passwords are created, many operating systems can be integrated with an enterprise-level directory service that meets or exceeds this requirement.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Disable Accounts after $ODV Days of Inactivity

The macOS _MUST_ be configured to disable accounts after $ODV days of inactivity.

This rule prevents malicious users from making use of unused accounts to gain access to the system while avoiding detection.

## Check

```
/usr/bin/pwpolicy -getaccountpolicies 2> /dev/null | /usr/bin/tail +2 | /usr/bin/xmllint --xpath '//dict/key[text()="policyAttributeInactiveDays"]/following-sibling::integer[1]/text()' -
```

# macOS Security Compliance Project: Limit Consecutive Failed Login Attempts to $ODV

The system _MUST_ be configured to limit the number of failed login attempts to a maximum of $ODV. When the maximum number of failed attempts is reached, the system _MUST_ prevent logins for a period of time after.

This rule protects against malicious users attempting to gain access to the system via brute-force hacking methods.

## Check

```
/usr/bin/pwpolicy -getaccountpolicies 2> /dev/null | /usr/bin/tail +2 | /usr/bin/xmllint --xpath '//dict/key[text()="policyAttributeMaximumFailedAuthentications"]/following-sibling::integer[1]/text()' - | /usr/bin/awk '{ if ($1 <= $ODV) {print "pass"} else {print "fail"}}' | /usr/bin/uniq
```

## Configuration profile

```
- PayloadContent:
  - maxFailedAttempts: $ODV
  PayloadType: com.apple.mobiledevice.passwordpolicy
```

# macOS Security Compliance Project: Set Account Lockout Time to $ODV Minutes

The macOS _MUST_ be configured to enforce a lockout time period of at least $ODV minutes when the maximum number of failed logon attempts is reached.

This rule protects against malicious users attempting to gain access to the system via brute-force hacking methods.

## Check

```
/usr/bin/pwpolicy -getaccountpolicies 2> /dev/null | /usr/bin/tail +2 | /usr/bin/xmllint --xpath '//dict/key[text()="autoEnableInSeconds"]/following-sibling::integer[1]/text()' - | /usr/bin/awk '{ if ($1/60 >= $ODV ) {print "pass"} else {print "fail"}}' | /usr/bin/uniq
```

## Configuration profile

```
- PayloadContent:
  - minutesUntilFailedLoginReset: $ODV
  PayloadType: com.apple.mobiledevice.passwordpolicy
```

# macOS Security Compliance Project: Require Passwords Contain a Minimum of One Numeric Character

The system _MUST_ be configured to require at least one numeric character be used when a password is created.

This rule enforces password complexity by requiring users to set passwords that are less vulnerable to malicious users.

NOTE: To comply with Executive Order 14028, "Improving the Nation's Cybersecurity", OMB M-22-09, "Moving the U.S. Government Toward Zero Trust Cybersecurity Principles", and NIST SP-800-63b, "Digital Identity Guidelines: Authentication and Lifecycle Management" federal, military, and intelligence communities must adopt the following configuration settings. Password policies must not require the use of complexity policies such as upper characters, lower characters, or special characters. Password policies must also not require the use of regular rotation. Password policies should define a minimum length. Multifactor authentication should be used where ever possible.

## Check

```
/usr/bin/pwpolicy -getaccountpolicies 2> /dev/null | /usr/bin/tail +2 | /usr/bin/xmllint --xpath '//dict/key[text()="policyIdentifier"]/following-sibling::*[1]/text()' - | /usr/bin/grep "requireAlphanumeric" -c
```

## Configuration profile

```
- PayloadContent:
  - requireAlphanumeric: true
  PayloadType: com.apple.mobiledevice.passwordpolicy
```

# macOS Security Compliance Project: Require Passwords to Match the Defined Custom Regular Expression

The macOS _MUST_ be configured to meet complexity requirements defined in $ODV.

This rule enforces password complexity by requiring users to set passwords that are less vulnerable to malicious users.

NOTE: To comply with Executive Order 14028, “Improving the Nation's Cybersecurity”, OMB M-22-09, “Moving the U.S. Government Toward Zero Trust Cybersecurity Principles”, and NIST SP-800-63b, “Digital Identity Guidelines: Authentication and Lifecycle Management” federal, military, and intelligence communities must adopt the following configuration settings. Password policies must not require the use of complexity policies such as upper characters, lower characters, or special characters. Password policies must also not require the use of regular rotation. Password policies should define a minimum length. Multifactor authentication should be used where ever possible.

NOTE: The configuration profile generated must be installed from an MDM server.

## Check

```
/usr/bin/pwpolicy -getaccountpolicies 2> /dev/null | /usr/bin/tail +2 | /usr/bin/xmllint --xpath 'boolean(//*[contains(text(),"policyAttributePassword matches '\''$ODV'\''")])' -
```

## Configuration profile

```
- PayloadContent:
  - customRegex:
      passwordContentDescription:
        default: Password must match custom regex.
      passwordContentRegex: $ODV
  PayloadType: com.apple.mobiledevice.passwordpolicy
```

# macOS Security Compliance Project: Automatically Remove or Disable Emergency Accounts within 72 Hours

The macOS is able to be configured to automatically remove or disable emergency accounts within 72 hours or less.

Emergency administrator accounts are privileged accounts established in response to crisis situations where the need for rapid account activation is required. Therefore, emergency account activation may bypass normal account authorization processes. If these accounts are disabled, system maintenance during emergencies may not be possible, thus adversely affecting system availability.

Although the ability to create and use emergency administrator accounts is necessary for performing system maintenance during emergencies, these accounts present vulnerabilities to the system if they are not disabled and removed when they are no longer needed. Configuring the macOS to automatically remove or disable emergency accounts within 72 hours of creation mitigates the risks posed if one were to be created and accidentally left active once the crisis is resolved.

Emergency administrator accounts are different from infrequently used accounts (i.e., local logon accounts used by system administrators when network or normal logon is not available). Infrequently used accounts also remain available and are not subject to automatic termination dates. However, an emergency administrator account is normally a different account created for use by vendors or system maintainers.

To address access requirements, many operating systems can be integrated with enterprise-level authentication/access mechanisms that meet or exceed access control policy requirements.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Force Password Change at Next Logon

The macOS is able to be configured to force users to change their password at next logon.

Temporary passwords are often used for new users when accounts are created. However, once logged in to the system, users must be immediately prompted to change to a permanent password of their creation.

For a user to change their password at next logon, run the following command:
[source,bash]
----
/usr/bin/pwpolicy -u [USER] -setpolicy "newPasswordRequired=1"
----
NOTE: Replace [USER] with the username that must change the password at next logon

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Prohibit Password Reuse for a Minimum of $ODV Generations

The device _MUST_ be configured to enforce a password history of at least $ODV previous passwords when a password is created.

This rule ensures that users are not allowed to re-use a password that was used in any of the $ODV previous password generations.

Limiting password reuse protects against malicious users attempting to gain access to the system via brute-force hacking methods.

## Check

```
/usr/bin/pwpolicy -getaccountpolicies 2> /dev/null | /usr/bin/tail +2 | /usr/bin/xmllint --xpath '//dict/key[text()="policyAttributePasswordHistoryDepth"]/following-sibling::*[1]/text()' - | /usr/bin/awk '{ if ($1 >= $ODV ) {print "pass"} else {print "fail"}}' | /usr/bin/uniq
```

## Configuration profile

```
- PayloadContent:
  - pinHistory: $ODV
  PayloadType: com.apple.mobiledevice.passwordpolicy
```

# macOS Security Compliance Project: Require Passwords Contain a Minimum of One Lowercase Character

The macOS _MUST_ be configured to require at least one lower-case character be used when a password is created.

This rule enforces password complexity by requiring users to set passwords that are less vulnerable to malicious users.

NOTE: To comply with Executive Order 14028, "Improving the Nation's Cybersecurity", OMB M-22-09, "Moving the U.S. Government Toward Zero Trust Cybersecurity Principles", and NIST SP-800-63b, "Digital Identity Guidelines: Authentication and Lifecycle Management" federal, military, and intelligence communities must adopt the following configuration settings. Password policies must not require the use of complexity policies such as upper characters, lower characters, or special characters. Password policies must also not require the use of regular rotation. Password policies should define a minimum length. Multifactor authentication should be used where ever possible.

NOTE: macOS 14 supports password policy complexity with custom regex deployed with a mobileconfig file. To use a mobileconfig file use *pwpolicy_custom_regex_enforce*.

## Check

```
/usr/bin/pwpolicy -getaccountpolicies 2> /dev/null | /usr/bin/tail +2 | /usr/bin/xmllint --xpath '//dict/key[text()="minimumAlphaCharactersLowerCase"]/following-sibling::integer[1]/text()' - | /usr/bin/awk '{ if ($1 >= $ODV ) {print "pass"} else {print "fail"}}'
```

# macOS Security Compliance Project: Restrict Maximum Password Lifetime to $ODV Days

The system _MUST_ be configured to enforce a maximum password lifetime limit of $ODV days.

This rule ensures that users are forced to change their passwords frequently enough to prevent malicious users from gaining and maintaining access to the system.

NOTE: To comply with Executive Order 14028, “Improving the Nation's Cybersecurity”, OMB M-22-09, “Moving the U.S. Government Toward Zero Trust Cybersecurity Principles”, and NIST SP-800-63b, “Digital Identity Guidelines: Authentication and Lifecycle Management” federal, military, and intelligence communities must adopt the following configuration settings. Password policies must not require the use of complexity policies such as upper characters, lower characters, or special characters. Password policies must also not require the use of regular rotation. Password policies should define a minimum length. Multifactor authentication should be used where ever possible.

## Check

```
/usr/bin/pwpolicy -getaccountpolicies 2> /dev/null | /usr/bin/tail +2 | /usr/bin/xmllint --xpath '//dict/key[text()="policyAttributeExpiresEveryNDays"]/following-sibling::*[1]/text()' - | /usr/bin/awk '{ if ($1 <= $ODV ) {print "pass"} else {print "fail"}}' | /usr/bin/uniq
```

## Configuration profile

```
- PayloadContent:
  - maxPINAgeInDays: $ODV
  PayloadType: com.apple.mobiledevice.passwordpolicy
```

# macOS Security Compliance Project: Require a Minimum Password Length of $ODV Characters

The operating system _MUST_ be configured to require a minimum of $ODV characters be used when a password is created.

This rule enforces password complexity by requiring users to set passwords that are less vulnerable to malicious users.

NOTE: To comply with Executive Order 14028, "Improving the Nation's Cybersecurity", OMB M-22-09, "Moving the U.S. Government Toward Zero Trust Cybersecurity Principles", and NIST SP-800-63b, "Digital Identity Guidelines: Authentication and Lifecycle Management" federal, military, and intelligence communities must adopt the following configuration settings. Password policies must not require the use of complexity policies such as upper characters, lower characters, or special characters. Password policies must also not require the use of regular rotation. Password policies should define a minimum length. Multifactor authentication should be used where ever possible.

## Check

```
/usr/bin/pwpolicy -getaccountpolicies 2>/dev/null | tail +2 | grep -oE "policyAttributePassword matches '.\{[0-9]+," | awk -F'[{,]' -v ODV=$ODV '{if ($2 > max) max=$2} END {print (max >= ODV) ? "pass" : "fail"}'
```

## Configuration profile

```
- PayloadContent:
  - minLength: $ODV
  PayloadType: com.apple.mobiledevice.passwordpolicy
```

# macOS Security Compliance Project: Set Minimum Password Lifetime to $ODV Hours

The macOS _MUST_ be configured to enforce a minimum password lifetime limit of $ODV hours.

This rule discourages users from cycling through their previous passwords to get back to a preferred one.

NOTE: To comply with Executive Order 14028, “Improving the Nation's Cybersecurity”, OMB M-22-09, “Moving the U.S. Government Toward Zero Trust Cybersecurity Principles”, and NIST SP-800-63b, “Digital Identity Guidelines: Authentication and Lifecycle Management” federal, military, and intelligence communities must adopt the following configuration settings. Password policies must not require the use of complexity policies such as upper characters, lower characters, or special characters. Password policies must also not require the use of regular rotation. Password policies should define a minimum length. Multifactor authentication should be used where ever possible.

## Check

```
/usr/bin/pwpolicy -getaccountpolicies 2> /dev/null | /usr/bin/tail +2 | /usr/bin/xmllint --xpath '//dict/key[text()="policyAttributeMinimumLifetimeHours"]/following-sibling::integer[1]/text()' - | /usr/bin/awk '{ if ($1 >= $ODV ) {print "pass"} else {print "fail"}}'
```

# macOS Security Compliance Project: Prevent the Use of Dictionary Words for Passwords

The macOS should be configured to forbid users to use dictionary words for passwords.

If the operating system allows users to select passwords based on dictionary words, this increases the window of opportunity for a malicious user to guess the password.

To prevent users from using dictionary words for passwords, many operating systems can be integrated with an enterprise-level directory service that meets or exceeds this requirement.

NOTE: To comply with Executive Order 14028, “Improving the Nation's Cybersecurity”, OMB M-22-09, “Moving the U.S. Government Toward Zero Trust Cybersecurity Principles”, and NIST SP-800-63b, “Digital Identity Guidelines: Authentication and Lifecycle Management” federal, military, and intelligence communities must adopt the following configuration settings. Password policies must not require the use of complexity policies such as upper characters, lower characters, or special characters. Password policies must also not require the use of regular rotation. Password policies should define a minimum length. Multifactor authentication should be used where ever possible.

NOTE: For systems not requiring mandatory smart card authentication or those that are not bound to a directory, the technology does not support this requirement. This is an applicable-does not meet finding.

# macOS Security Compliance Project: Prohibit Repeating, Ascending, and Descending Character Sequences

The system _MUST_ be configured to prohibit the use of repeating, ascending, and descending character sequences when a password is created.

This rule enforces password complexity by requiring users to set passwords that are less vulnerable to malicious users.

NOTE: To comply with Executive Order 14028, “Improving the Nation's Cybersecurity”, OMB M-22-09, “Moving the U.S. Government Toward Zero Trust Cybersecurity Principles”, and NIST SP-800-63b, “Digital Identity Guidelines: Authentication and Lifecycle Management” federal, military, and intelligence communities must adopt the following configuration settings. Password policies must not require the use of complexity policies such as upper characters, lower characters, or special characters. Password policies must also not require the use of regular rotation. Password policies should define a minimum length. Multifactor authentication should be used where ever possible.

NOTE: pwpolicy_simple_sequence_disable prevents use of passwords which are regularly found in compromised password lists.

## Check

```
/usr/bin/pwpolicy -getaccountpolicies 2> /dev/null | /usr/bin/tail +2 | /usr/bin/xmllint --xpath '//dict/key[text()="policyIdentifier"]/following-sibling::*[1]/text()' - | /usr/bin/grep "allowSimple" -c
```

## Configuration profile

```
- PayloadContent:
  - allowSimple: false
  PayloadType: com.apple.mobiledevice.passwordpolicy
```

# macOS Security Compliance Project: Require Passwords Contain a Minimum of One Special Character

The macOS _MUST_ be configured to require at least one special character be used when a password is created.

Special characters are those characters that are not alphanumeric. Examples include: ~ ! @ # $ % ^ *.

This rule enforces password complexity by requiring users to set passwords that are less vulnerable to malicious users.

NOTE: To comply with Executive Order 14028, "Improving the Nation's Cybersecurity", OMB M-22-09, "Moving the U.S. Government Toward Zero Trust Cybersecurity Principles", and NIST SP-800-63b, "Digital Identity Guidelines: Authentication and Lifecycle Management" federal, military, and intelligence communities must adopt the following configuration settings. Password policies must not require the use of complexity policies such as upper characters, lower characters, or special characters. Password policies must also not require the use of regular rotation. Password policies should define a minimum length. Multifactor authentication should be used where ever possible.

## Check

```
/usr/bin/pwpolicy -getaccountpolicies 2>/dev/null | /usr/bin/tail -n +2 | /usr/bin/xmllint --xpath "//string[contains(text(), \"policyAttributePassword matches '(.*[^a-zA-Z0-9].*){\")]" - 2>/dev/null | /usr/bin/awk -F"{|}" '{if ($2 >= $ODV) {print "pass"} else {print "fail"}}'
```

## Configuration profile

```
- PayloadContent:
  - minComplexChars: $ODV
  PayloadType: com.apple.mobiledevice.passwordpolicy
```

# macOS Security Compliance Project: Automatically Remove or Disable Temporary User Accounts within 72 Hours

The macOS is able to be configured to set an automated termination for 72 hours or less for all temporary accounts upon account creation.

If temporary user accounts remain active when no longer needed or for an excessive period, these accounts may be targeted by attackers to gain unauthorized access. To mitigate this risk, automated termination of all temporary accounts _MUST_ be set to 72 hours (or less) when the temporary account is created.

If no policy is enforced by a directory service, a password policy can be set with the "pwpolicy" utility. The variable names may vary depending on how the policy was set.

If there are no temporary accounts defined on the system, this is Not Applicable.

NOTE: The technology supports this requirement and cannot be configured to be out of compliance. The technology inherently meets this requirement.

# macOS Security Compliance Project: Automatically Remove or Disable Temporary or Emergency User Accounts within 72 Hours

The macOS is able to be configured to set an automated termination for 72 hours or less for all temporary or emergency accounts upon account creation.

Emergency administrator accounts are privileged accounts established in response to crisis situations where the need for rapid account activation is required. Therefore, emergency account activation may bypass normal account authorization processes. If these accounts are disabled, system maintenance during emergencies may not be possible, thus adversely affecting system availability.

Although the ability to create and use emergency administrator accounts is necessary for performing system maintenance during emergencies, these accounts present vulnerabilities to the system if they are not disabled and removed when they are no longer needed. Configuring the macOS to automatically remove or disable emergency accounts within 72 hours of creation mitigates the risks posed if one were to be created and accidentally left active once the crisis is resolved.

Emergency administrator accounts are different from infrequently used accounts (i.e., local logon accounts used by system administrators when network or normal logon is not available). Infrequently used accounts also remain available and are not subject to automatic termination dates. However, an emergency administrator account is normally a different account created for use by vendors or system maintainers.

To address access requirements, many operating systems can be integrated with enterprise-level authentication/access mechanisms that meet or exceed access control policy requirements.

If temporary or emergency user accounts remain active when no longer needed or for an excessive period, these accounts may be targeted by attackers to gain unauthorized access. To mitigate this risk, automated termination of all temporary or emergency accounts _MUST_ be set to 72 hours (or less) when the temporary or emergency account is created.

If no policy is enforced by a directory service, a password policy can be set with the "pwpolicy" utility. The variable names may vary depending on how the policy was set.

If there are no temporary or emergency accounts defined on the system, this is Not Applicable.

## Check

```
/usr/bin/pwpolicy -u USERNAME getaccountpolicies
```

# macOS Security Compliance Project: Require Passwords Contain a Minimum of One Uppercase Character

The macOS should be configured to forbid users to use dictionary words for passwords.

If the operating system allows users to select passwords based on dictionary words, this increases the window of opportunity for a malicious user to guess the password.

To prevent users from using dictionary words for passwords, many operating systems can be integrated with an enterprise-level directory service that meets or exceeds this requirement.

NOTE: To comply with Executive Order 14028, “Improving the Nation's Cybersecurity”, OMB M-22-09, “Moving the U.S. Government Toward Zero Trust Cybersecurity Principles”, and NIST SP-800-63b, “Digital Identity Guidelines: Authentication and Lifecycle Management” federal, military, and intelligence communities must adopt the following configuration settings. Password policies must not require the use of complexity policies such as upper characters, lower characters, or special characters. Password policies must also not require the use of regular rotation. Password policies should define a minimum length. Multifactor authentication should be used where ever possible.

## Check

```
/usr/bin/pwpolicy -getaccountpolicies 2> /dev/null | /usr/bin/tail +2 | /usr/bin/xmllint --xpath '//dict/key[text()="minimumAlphaCharactersUpperCase"]/following-sibling::integer[1]/text()' - | /usr/bin/awk '{ if ($1 >= $ODV ) {print "pass"} else {print "fail"}}'
```

# macOS Security Compliance Project: CIS Manual Recommendations

List of CIS recommendations that are manual check in the CIS macOS Benchmark.

[cols="15%h, 85%a"]
|===
|Section
|System Settings

|Recommendations
|2.1.1.1 Audit iCloud Passwords & Keychain +
2.1.1.2 Audit iCloud Drive +
2.1.1.4 Audit Security Keys Used With Apple Accounts +
2.1.1.5 Audit Freeform Sync to iCloud +
2.1.1.6 Audit Find My Mac +
2.3.3.11 Ensure Computer Name Does Not Contain PII or Protected Organizational Information +
2.3.5.1 Ensure 'allowUIConfigurationProfileInstallation' Is Set to Disabled +
2.4.1 Audit Menu Bar and Control Center Icons +
2.5.1.1 Configure Access Apple Private Cloud Compute for Organizational Compliance +
2.5.2.2 Ensure Listen for (Siri) Is Disabled +
2.6.1.3 Audit Location Services Access +
2.6.2.1 Audit Full Disk Access for Applications +
2.6.3.5 Ensure Share iCloud Analytics Is Disabled +
2.6.7 Audit Lockdown Mode +
2.7.2 Audit iPhone Mirroring +
2.8.1 Audit Universal Control Settings +
2.10.1.1 Ensure the OS Is Not Active When Resuming from Standby (Intel) +
2.12.2 Audit Touch ID +
2.14.1 Audit Game Center Settings +
2.15.1 Audit Notification Settings +
2.16.1 Audit Wallet & Apple Pay Settings +
2.17.1 Audit Internet Accounts for Authorized Use +
|===

[cols="15%h, 85%a"]
|===
|Section
|Logging and Auditing

|Recommendations
|3.6 Audit Software Inventory
|===

[cols="15%h, 85%a"]
|===
|Section
|System Access, Authentication and Authorization

|Recommendations
|5.2.3 Ensure Complex Password Must Contain Alphabetic Characters Is Configured +
5.2.4 Ensure Complex Password Must Contain Numeric Character Is Configured +
5.2.5 Ensure Complex Password Must Contain Special Character Is Configured +
5.2.6 Ensure Complex Password Must Contain Uppercase and Lowercase Characters Is Configured +
5.3.3 Audit Connected FAT32 and ExFAT Drives +
|===

[cols="15%h, 85%a"]
|===
|Section
|Applications

|Recommendations
|6.1.1 Audit Show All Filename Extensions +
6.2.1 Ensure Protect Mail Activity in Mail Is Enabled +
6.3.2 Audit History and Remove History Items +
6.3.5 Audit Hide IP Address in Safari Setting +
6.3.8 Audit Autofill +
6.3.9 Audit Pop-up Windows +
6.5.1 Audit Passwords +
|===

# macOS Security Compliance Project: CIS Manual Recommendations

List of CIS recommendations that are manual check in the CIS macOS Benchmark.

[cols="15%h, 85%a"]
|===
|Section
|System Settings

|Recommendations
|2.1.1.1 Audit iCloud Passwords & Keychain +
2.1.1.2 Audit iCloud Drive +
2.1.1.4 Audit Security Keys Used With Apple Accounts +
2.1.1.5 Audit Freeform Sync to iCloud +
2.1.1.6 Audit Find My Mac +
2.3.3.11 Ensure Computer Name Does Not Contain PII or Protected Organizational Information +
2.3.5.1 Ensure 'allowUIConfigurationProfileInstallation' Is Set to Disabled +
2.4.1 Audit Menu Bar and Control Center Icons +
2.5.1.1 Configure Access Apple Private Cloud Compute for Organizational Compliance +
2.5.2.2 Ensure Listen for (Siri) Is Disabled +
2.6.1.3 Audit Location Services Access +
2.6.2.1 Audit Full Disk Access for Applications +
2.6.3.5 Ensure Share iCloud Analytics Is Disabled +
2.6.7 Audit Lockdown Mode +
2.7.2 Audit iPhone Mirroring +
2.8.1 Audit Universal Control Settings +
2.10.1.1 Ensure the OS Is Not Active When Resuming from Standby (Intel) +
2.12.2 Audit Touch ID +
2.14.1 Audit Game Center Settings +
2.15.1 Audit Notification Settings +
2.16.1 Audit Wallet & Apple Pay Settings +
2.17.1 Audit Internet Accounts for Authorized Use +
|===

[cols="15%h, 85%a"]
|===
|Section
|Logging and Auditing

|Recommendations
|3.6 Audit Software Inventory
|===

[cols="15%h, 85%a"]
|===
|Section
|System Access, Authentication and Authorization

|Recommendations
|5.2.3 Ensure Complex Password Must Contain Alphabetic Characters Is Configured +
5.2.4 Ensure Complex Password Must Contain Numeric Character Is Configured +
5.2.5 Ensure Complex Password Must Contain Special Character Is Configured +
5.2.6 Ensure Complex Password Must Contain Uppercase and Lowercase Characters Is Configured +
5.3.3 Audit Connected FAT32 and ExFAT Drives +
|===

[cols="15%h, 85%a"]
|===
|Section
|Applications

|Recommendations
|6.1.1 Audit Show All Filename Extensions +
6.2.1 Ensure Protect Mail Activity in Mail Is Enabled +
6.3.2 Audit History and Remove History Items +
6.3.5 Audit Hide IP Address in Safari Setting +
6.3.8 Audit Autofill +
6.3.9 Audit Pop-up Windows +
6.5.1 Audit Passwords +
|===

# macOS Security Compliance Project: CIS Manual Recommendations

List of CIS recommendations that are manual check in the CIS macOS Benchmark.

[cols="15%h, 85%a"]
|===
|Section
|System Settings

|Recommendations
|2.1.1.1 Audit iCloud Passwords & Keychain +
2.1.1.2 Audit iCloud Drive +
2.1.1.4 Audit Security Keys Used With Apple Accounts +
2.1.1.5 Audit Freeform Sync to iCloud +
2.1.1.6 Audit Find My Mac +
2.3.3.11 Ensure Computer Name Does Not Contain PII or Protected Organizational Information +
2.3.5.1 Ensure 'allowUIConfigurationProfileInstallation' Is Set to Disabled +
2.4.1 Audit Menu Bar and Control Center Icons +
2.5.1.1 Configure Access Apple Private Cloud Compute for Organizational Compliance +
2.5.2.2 Ensure Listen for (Siri) Is Disabled +
2.6.1.3 Audit Location Services Access +
2.6.2.1 Audit Full Disk Access for Applications +
2.6.3.5 Ensure Share iCloud Analytics Is Disabled +
2.6.7 Audit Lockdown Mode +
2.7.2 Audit iPhone Mirroring +
2.8.1 Audit Universal Control Settings +
2.12.2 Audit Touch ID +
2.14.1 Audit Game Center Settings +
2.15.1 Audit Notification Settings +
2.16.1 Audit Wallet & Apple Pay Settings +
2.17.1 Audit Internet Accounts for Authorized Use +
|===

[cols="15%h, 85%a"]
|===
|Section
|Logging and Auditing

|Recommendations
|3.6 Audit Software Inventory
|===

[cols="15%h, 85%a"]
|===
|Section
|System Access, Authentication and Authorization

|Recommendations
|5.2.3 Ensure Complex Password Must Contain Alphabetic Characters Is Configured +
5.2.4 Ensure Complex Password Must Contain Numeric Character Is Configured +
5.2.5 Ensure Complex Password Must Contain Special Character Is Configured +
5.2.6 Ensure Complex Password Must Contain Uppercase and Lowercase Characters Is Configured +
5.3.3 Audit Connected FAT32 and ExFAT Drives +
|===

[cols="15%h, 85%a"]
|===
|Section
|Applications

|Recommendations
|6.1.1 Audit Show All Filename Extensions +
6.2.1 Ensure Protect Mail Activity in Mail Is Enabled +
6.3.2 Audit History and Remove History Items +
6.3.5 Audit Hide IP Address in Safari Setting +
6.3.8 Audit AutoFill +
6.3.9 Audit Pop-up Windows +
6.5.1 Audit Passwords +
|===

# macOS Security Compliance Project: Out of Scope Supplemental

There are several requirements defined in National Institute of Standards and Technology (NIST) Special Publication (SP) 800-53, Security and Privacy Controls for Information Systems and Organizations, Revision 5 that can be met by making configuration changes to the operating system. However, NIST SP 800-53 (Rev. 5) contains a broad set of guidelines that attempt to address all aspects of an information system or systems within an organization. Because the macOS Security Compliance Project is tailored specifically to macOS, some requirements defined in NIST SP 800-53 (Rev. 5) are not applicable.

This supplemental contains those controls that are assigned to a baseline in NIST SP 800-53 (Rev. 5) which cannot be addressed with a technical configuration for macOS. These controls can be accomplished though administrative or procedural processes within an organization or via integration of the macOS system into enterprise information systems which are configured to protect the systems within.

[cols="15%h, 85%a"]
|===

|Family
|Access Control (AC)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=AC-1[AC-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=AC-2[AC-2], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=AC-3[AC-3(14)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=AC-14[AC-14], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=AC-17[AC-17(4)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=AC-22[AC-22]

|===

[cols="15%h, 85%a"]
|===

|Family
|Awareness and Training (AT)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=AT-1[AT-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=AT-2[AT-2], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=AT-3[AT-3], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=AT-4[AT-4]
|===

[cols="15%h, 85%a"]
|===

|Family
|Audit and Accountability (AU)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=AU-1[AU-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=AU-6[AU-6], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=AU-9[AU-9(2)]
|===

[cols="15%h, 85%a"]
|===

|Family
|Security Assessment and Authorization (CA)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CA-1[CA-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CA-2[CA-2], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CA-3[CA-3], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CA-3[CA-3(6)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CA-5[CA-5], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CA-6[CA-6], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CA-7[CA-7], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CA-7[CA-7(4)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CA-9[CA-9]
|===

[cols="15%h, 85%a"]
|===

|Family
|Configuration Management (CM)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CM-1[CM-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CM-4[CM-4], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CM-8[CM-8], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CM-10[CM-10], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CM-11[CM-11]
|===

[cols="15%h, 85%a"]
|===

|Family
|Contingency Planning (CP)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CP-1[CP-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CP-2[CP-2], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CP-3[CP-3], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CP-4[CP-4], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CP-9[CP-9], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=CP-10[CP-10]
|===

[cols="15%h, 85%a"]
|===

|Family
|Identification and Authentication (IA)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=IA-1[IA-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=IA-8[IA-8(1)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=IA-8[IA-8(2)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=IA-8[IA-8(3)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=IA-8[IA-8(4)]
|===

[cols="15%h, 85%a"]
|===

|Family
|Incident Response (IR)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=IR-1[IR-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=IR-2[IR-2], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=IR-4[IR-4], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=IR-5[IR-5], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=IR-6[IR-6], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=IR-7[IR-7], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=IR-8[IR-8]
|===

[cols="15%h, 85%a"]
|===

|Family
|Maintenance (MA)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=MA-1[MA-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=MA-2[MA-2], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=MA-5[MA-5]
|===

[cols="15%h, 85%a"]
|===

|Family
|Media Protection (MP)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=MP-1[MP-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=MP-2[MP-2], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=MP-6[MP-6], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=MP-7[MP-7]
|===

[cols="15%h, 85%a"]
|===

|Family
|Physical and Environmental Protection (PE)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PE-1[PE-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PE-2[PE-2], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PE-3[PE-3], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PE-6[PE-6], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PE-8[PE-8], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PE-12[PE-12], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PE-13[PE-13], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PE-14[PE-14], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PE-15[PE-15],  link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PE-16[PE-16]
|===

[cols="15%h, 85%a"]
|===

|Family
|Planning (PL)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PL-1[PL-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PL-2[PL-2], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PL-4[PL-4]
|===

[cols="15%h, 85%a"]
|===

|Family
|Personnel Security (PS)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PS-1[PS-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PS-2[PS-2], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PS-3[PS-3], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PS-4[PS-4], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PS-5[PS-5], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PS-6[PS-6], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PS-7[PS-7], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=PS-8[PS-8]
|===

[cols="15%h, 85%a"]
|===

|Family
|Risk Assessment (RA)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=RA-1[RA-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=RA-2[RA-2], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=RA-3[RA-3], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=RA-5[RA-5]
|===

[cols="15%h, 85%a"]
|===

|Family
|System and Services Acquisition (SA)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SA-1[SA-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SA-2[SA-2], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SA-3[SA-3], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SA-4[SA-4], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SA-4[SA-4(10)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SA-5[SA-5], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SA-9[SA-9]
|===

[cols="15%h, 85%a"]
|===

|Family
|System and Communications Protection (SC)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SC-1[SC-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SC-7[SC-7(3)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SC-7[SC-7(7)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SC-7[SC-7(8)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SC-7[SC-7(18)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SC-7[SC-7(21)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SC-12[SC-12], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SC-12[SC-12(1)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SC-20[SC-20], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SC-22[SC-22], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SC-23[SC-23]
|===

[cols="15%h, 85%a"]
|===

|Family
|System and Information Integrity (SI)

|Controls
|link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SI-1[SI-1], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SI-4[SI-4], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SI-4[SI-4(2)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SI-4[SI-4(4)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SI-4[SI-4(5)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SI-4[SI-4(12)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SI-4[SI-4(14)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SI-4[SI-4(20)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SI-4[SI-4(22)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SI-5[SI-5], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SI-7[SI-7(2)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SI-8[SI-8(2)], link:https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/release-search#!/control?version=5.1&number=SI-12[SI-12]
|===

# macOS Security Compliance Project: FileVault Supplemental

The supplemental guidance found in this section is applicable for the following rules:
  * system_settings_filevault_enforce

In macOS the internal Apple File System (APFS) data volume can be protected by FileVault. The system volume is always cryptographically protected (T2 and Apple Silicon) and is a read-only volume.

NOTE: FileVault uses an AES-XTS data encryption algorithm to protect full volumes of internal and external storage. Macs with a secure enclave (T2 and Apple Silicon) utilize the hardware security features of the architecture.

FileVault is described in detail here: link:https://support.apple.com/guide/security/volume-encryption-with-filevault-sec4c6dc1b6e/web[].

FileVault can be enabled in two ways within the macOS. It can be managed using the fdesetup command or by a Configuration Profile. When enabling FileVault via either of the aforementioned methods, you will be required to enter a username and password, which must be a local Open Directory account with a valid SecureToken password.

[discrete]
==== Using the fdesetup Command
When enabling FileVault via the command line in the Terminal application, you can run the following command.
[source,bash]
----
/usr/bin/fdesetup enable
----
Running this command will prompt you for a username and password and then enable FileVault and return the personal recovery key. There are a number of management features available when managing FileVault via the command line that are not available when using a configuration profile. More information on these management features is available in the man page for `fdesetup`.

NOTE: Apple has deprecated `fdesetup` command line tool from recognizing user name and password for security reasons and may remove the ability in future versions of macOS.

[discrete]
==== Using a Configuration Profile

When managing FileVault with a configuration profile, you must deploy a profile with the payload type `com.apple.MCX.FileVault2`. When using the Enable key to enable FileVault with a configuration profile, you must include 1 of the following:

[source,xml]
----
<key>Enable</key>
<string>On</string>
<key>Defer</key>
<true/>
----
[source,xml]
----
<key>Enable</key>
<string>On</string>
<key>UserEntersMissingInfo</key>
<true/>
----

If using the Defer key it will prompt for the user name and password at logout.

The `UserEntersMissingInfo` key will only work if installed through manual installation, and it will prompt for the username and password immediately.

When using a configuration profile, you can escrow the Recovery key to a Mobile Device Management (MDM) server. Documentation for that can be found on Apple's Developer site: link:https://developer.apple.com/documentation/devicemanagement/fderecoverykeyescrow[].

It's recommended that you use a Personal Recovery key instead of an Institutional key as it will generate a specific key for each device. You can find more guidance on choosing a recover key here: link:https://docs.jamf.com/technical-papers/jamf-pro/administering-filevault-macos/10.7.1/Choosing_a_Recovery_Key.html[].

NOTE: On Intel Macs, FileVault only supports password-based unlock and cannot be done using a smartcard. Smartcard unlock for FileVault is supported on Apple Silicon Macs.

# macOS Security Compliance Project: Packet Filter (pf) Supplemental

The supplemental guidance found in this section is applicable for the following rules:

*	os_firewall_default_deny_require

macOS contains an application layer firewall (ALF) and a packet filter (PF) firewall.

  * The ALF can block incoming traffic on a per-application basis and prevent applications from gaining control of network ports, but it cannot be configured to block outgoing traffic.
  ** More information on the ALF can be found here: https://support.apple.com/en-ca/HT201642

  *  The PF firewall can manipulate virtually any packet data and is highly configurable.
  ** More information on the BF firewall can be found here: https://www.openbsd.org/faq/pf/index.html

Below is a script that configures ALF and the PF firewall to meet the requirements defined in NIST SP 800-53 (Rev. 5). The script will make sure the application layer firewall is enabled, set logging to "detailed", set built-in signed applications to automatically receive incoming connections, and set downloaded signed applications to automatically receive incoming connections. It will then create a custom rule set and copy `com.apple.pfctl.plist` from `/System/Library/LaunchDaemons/` into the `/Library/LaunchDaemons` folder and name it `800-53.pfctl.plist`. This is done to not conflict with the system's pf ruleset.

The custom pf rules are created at `/etc/pf.anchors/800_53_pf_anchors`.

The ruleset will block connections on the following ports:

[%header,width="100%",cols="3,7"]
|===
^.^|Port
^.^|Service

|548
|Apple File Protocol (AFP)

|1900
|Bonjour

|79
|Finger

|20, 21
|File Transfer Protocol (FTP)

|80
|HTTP

|icmp
|ping

|143
|Internet Message Access Protocol (IMAP)

|993
|Internet Message Access Protocol over SSL (IMAPS)

|3689
|Music Sharing

|5353
|mDNSResponder

|2049
|Network File System (NFS)

|49152
|Optical Media Sharing

|110
|Post Office Protocol (POP3)

|995
|Post Office Protocol Secure (POP3S)

|631
|Printer Sharing

|3031
|Remote Apple Events

|5900
|Screen Sharing

|137, 138, 138, 445
|Samba (SMB)

|25
|Simple Mail Transfer Protocol (SMTP)

|22
|Secure Shell (SSH)

|23
|Telnet

|69
|Trivial File Transfer Protocol (TFTP)

|540
|Unix-to-Unix Copy (UUCP)

|===

For more on configuring the PF firewall check out the man pages on `pf.conf` and `pfctl`.

[source,bash]
----
include::../../includes/enablePF-mscp.sh[]
----

# macOS Security Compliance Project: Password Policy Supplemental

To comply with Executive Order 14028, “Improving the Nation's Cybersecurity”, OMB M-22-09, “Moving the U.S. Government Toward Zero Trust Cybersecurity Principles”, and NIST SP-800-63b, “Digital Identity Guidelines: Authentication and Lifecycle Management” federal, military, and intelligence communities must adopt the following configuration settings:

  * Password policies must not require the use of complexity policies such as upper characters, lower characters, or special characters.
  * Password policies must also not require the use of regular rotation.

In accordance with these requirements, the following rules, while they remain on specific benchmarks, have been removed from any of the NIST 800-53r5 baselines as recommendations.

  * pwpolicy_alpha_numeric_enforce
  * pwpolicy_custom_regex_enforce
  * pwpolicy_lower_case_character_enforce.yaml
  * pwpolicy_max_lifetime_enforce
  * pwpolicy_minimum_lifetime_enforce
  * pwpolicy_prevent_dictionary_words
  * pwpolicy_simple_sequence_disable
  * pwpolicy_special_character_enforce
  * pwpolicy_upper_case_character_enforce.yaml

If an organization has requirements to implement additional password policies, the remainder of this supplemental discusses the following password policy rules:

  * pwpolicy_lower_case_character_enforce
  * pwpolicy_upper_case_character_enforce
  * pwpolicy_account_inactivity_enforce
  * pwpolicy_minimum_lifetime_enforce

Password policies should be enforced as much as possible via Configuration Profiles. However, the following policies are currently not enforceable via Configuration Profiles, and must therefore be enabled using the `pwpolicy` command:

  * Enforcing at least 1 lowercase character
  * Enforcing at least 1 uppercase character
  * Disabling an account after 35 days of inactivity
  * Password minimum lifetime

To set the local policy to meet these requirements, save the following XML password policy to a file.

[source,xml]
----
include::../../includes/pwpolicy.xml[]
----

Run the following command to load the new policy file, substituting the path to the file in place of "$pwpolicy_file".

[source,bash]
----
/usr/bin/pwpolicy setaccountpolicies $pwpolicy_file
----

[NOTE]
====
If directory services is being utilized, password policies should come from the domain.
====

[WARNING]
====
In order to apply any password policy, the `allowPasscodeModification` setting in `com.apple.applicationaccess` must not be set to `false`.
====

# macOS Security Compliance Project: Smartcard Supplemental

The supplemental guidance found in this section is applicable for the following rules:

  * auth_ssh_password_authentication_disable
  * auth_smartcard_enforce
  * auth_smartcard_certificate_trust_enforce_moderate
  * auth_smartcard_certificate_trust_enforce_high
  * auth_smartcard_allow
  * auth_pam_sudo_smartcard_enforce
  * auth_pam_su_smartcard_enforce
  * auth_pam_login_smartcard_enforce

macOS supports smartcards, such as U.S. Personal Identity Verification (PIV) cards and U.S. Department of Defense Common Access Cards (CAC). Smartcards can be used on a macOS for the following:

  * Authentication (Loginwindow, Screensaver, SSH, PKINIT, Safari, Finder, and PAM Authorization (`sudo`, `login`, and `su`) )
  * Digital Encryption
  * Digital Signing
  * Remote Access (VPN:L2TP)
  * Port-based Network Access Control (802.1X)
  * Keychain Unlock

macOS has built-in support for USB CCID class-compliant smartcard readers.

[discrete]
==== Smartcard Pairing
The default method for using smartcards in macOS is a method called "local account pairing". Local account pairing is automatically initiated when a user inserts a smartcard into the Mac. The user is prompted to pair their smartcard with their account. If a user receives a new smartcard, the previous card must be unpaired, and the new card paired to the account. Local account pairing employs fixed key mapping with the hash of a public key on the user's smartcard with a local account.

[discrete]
==== Smartcard Attribute Mapping
Smartcards can be used to authenticate against a directory via attribute mapping configured in `/private/etc/SmartcardLogin.plist`. This file takes precedence over local account pairing. Attribute mapping matches the configured certificate field values from the smart card to the value in a directory. This may be used with network accounts, mobile accounts, or local accounts.

[discrete]
==== Smartcard Management in macOS

The following settings are available to manage smartcards (com.apple.security.smartcard):

[%header,cols="2,1,7"]
|===
|Key
|Type
|Value

<.^|userPairing
^.^|bool
|If false, users will not get the pairing dialog, although existing pairings will still work.

<.^|allowSmartCard
^.^|bool
|If false, the SmartCard is disabled for logins, authorizations, and screensaver unlocking. It is still allowed for other functions, such as signing emails and web access. A restart is required for a change of setting to take effect.

<.^|checkCertificateTrust
^.^|int
a|Valid values are 0-3:

- 0: certificate trust check is turned off

- 1: certificate trust check is turned on. Standard validity check is being performed but this does not include additional revocation checks.

- 2: certificate trust check is turned on, and a soft revocation check is performed. Until the certificate is explicitly rejected by CRL/OCSP, it is considered valid. This implies that unavailable/unreachable CRL/OCSP allows this check to succeed.

- 3: certificate trust check is turned on, plus a hard revocation check is performed. Unless CRL/OCSP explicitly states that "this certificate is OK", the certificate is considered invalid. This is the most secure value for this setting.

<.^|oneCardPerUser
^.^|bool
|If true, a user can pair with only one smartcard, although existing pairings will be allowed if already set up.

<.^|enforceSmartCard
^.^|bool
|If true, a user can only login or authenticate with a smartcard.

<.^|tokenRemovalAction
^.^|int
|If 1, the screen saver will automatically when the smartcard is removed.

<.^|allowUnmappedUsers
^.^|int
|If 1, allows users who are in a directory group to be exempt from smartcard-only enforcement. The group allowed for exemption is defined in /private/etc/SmartcardLogin.plist

|===

A custom configuration profile (`com.apple.loginwindow`) should be created to disable automatic login when FileVault is enabled. This ensures that authorized users boot their Macs, enter a password at the pre-boot screen (which decrypts the boot volume), and are then presented with a login window where they can authenticate with a smartcard.

[%header,cols="2,1,7"]
|===
|Key
|Type
|Value

<.^|DisableFDEAutoLogin
^.^|bool
|If true, both Extensible Firmware Interface (EFI) login password and loginwindow PIN are required.

|===

NOTE: DisableFDEAutoLogin does not have to be set on Apple Silicon based macOS systems that are smartcard enforced as smartcards are available at pre-boot.

[discrete]
==== Trusted Authorities
The macOS allows users to specify which certificate authorities (CA) can be used for trust evaluation during smartcard authentication. Only CAs listed in the TrustedAuthorities section of the SmartcardLogin.plist will be evaluated as trusted. This setting only works if `checkCertificateTrust` is set to either 1, 2, or 3 in `com.apple.security.smartcard`.

To get the SHA-256 hash in the correct format, run the following command within terminal:
[source,bash]
----
/usr/bin/openssl x509 -noout -fingerprint -sha256 -inform pem -in <issuer cert> | /usr/bin/awk -F '=' '{print $2}' |  /usr/bin/sed 's/://g'
----

To configure Trusted Authorities, the `SmartcardLogin.plist` should be minimally configured as below:

[source,xml]
----
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>AttributeMapping</key>
    <dict>
          <key>fields</key>
          <array>
              <string>NT Principal Name</string>
          </array>
          <key>formatString</key>
          <string>Kerberos:$1</string>
          <key>dsAttributeString</key>
          <string>dsAttrTypeStandard:AltSecurityIdentities</string>
    </dict>
    <key>TrustedAuthorities</key>
  <array>
      <string>SHA256_HASH_OF_CERTDOMAIN_1,SHA256_HASH_OF_CERTDOMAIN_2</string>
  </array>
</dict>
</plist>
----

[discrete]
==== Smartcard Enforcement Exemption

[discrete]
===== Group Exemption

Starting in macOS 10.15, enforcement on a system can be granularly configured by adding a field to `/private/etc/SmartcardLogin.plist`. The `NotEnforcedGroup` can be added to the file to list a Directory group that will not be included in smartcard enforcement. In order to activate this feature, `enforceSmartCard` and `allowUnmappedUsers` must be applied via a configuration profile (`com.apple.security.smartcard`).

To configure the `NotEnforcedGroup`, the `SmartcardLogin.plist` should be minimally configured as follows:
[source,xml]
----
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>AttributeMapping</key>
    <dict>
          <key>fields</key>
          <array>
              <string>NT Principal Name</string>
          </array>
          <key>formatString</key>
          <string>Kerberos:$1</string>
          <key>dsAttributeString</key>
          <string>dsAttrTypeStandard:AltSecurityIdentities</string>
    </dict>
    <key>TrustedAuthorities</key>
  <array>
      <string>SHA256_HASH_OF_CERTDOMAIN_1,SHA256_HASH_OF_CERTDOMAIN_2</string>
  </array>
    <key>NotEnforcedGroup</key>
    <string>EXEMPTGROUP</key>
</dict>
</plist>
----

Once a system is configured for the `NotEnforcedGroup` a user can be added to the assigned group by running the following:
[source,bash]
----
/usr/sbin/dseditgroup -o edit -a <exempt_user> -t user <notenforcegroup>
----

[discrete]
===== User Exemption

Alternatively, if a single user needs to be exempt for a period of time, `kDSNativeAttrTypePrefix:SmartCardEnforcement` can be set in the user's Open Directory record. The following values can be set:

* 0 - The system default is respected.
* 1 - Smartcard enforcement is enabled.
* 2 - Smartcard enforcement is disabled.

NOTE: In Active Directory environments, the value of the `userAccountControl` attribute is respected.

Run the following command to set the exemption when booted from macOS:
[source,bash]
----
/usr/bin/dscl . -append /Users/<username> SmartCardEnforcement 2
----

Run the following command to set the exemption when booted from Recovery:
[source,bash]
----
/usr/bin/defaults write /Volumes/Macintosh\ HD/var/db/dslocal/nodes/Default/users/<username> SmartCardEnforcement -array-add 2
----
NOTE: When booted to recovery on an Apple Silicon Mac, run the following after setting the exemption.
`/usr/sbin/diskutil apfs updatePreboot /Volumes/Macintosh\ HD`

[discrete]
===== Temporary Exemption

On an Apple Silicon Mac, if a temporary exemption is needed, `security filevault skip-sc-enforcement` will disable smartcard enforcement on next boot only.

Run the following command to set the temporary exemption when booted from Recovery:
[source,bash]
----
/usr/bin/security filevault skip-sc-enforcement <data volume UUID> set
----

To obtain the `data volume UUID` run the following:
[source,bash]
----
/usr/sbin/diskutil apfs listGroups | /usr/bin/awk -F: '/ Data/ { getline; gsub(/ /,""); print $2}'
----

[discrete]
==== Pluggable Authentication Module (PAM)

Terminal sessions in macOS can be configured for smartcard enforcement by modifying the PAM modules for `sudo`, `su`, and `login`.

[source,bash]
----
/etc/pam.d/sudo
# sudo: auth account password session
auth        sufficient    pam_smartcard.so
auth        required      pam_opendirectory.so
auth        required      pam_deny.so
account     required      pam_permit.so
password    required      pam_deny.so
session     required      pam_permit.so
----

[source,bash]
----
/etc/pam.d/su
# su: auth account password session
auth        sufficient    pam_smartcard.so
auth        required      pam_rootok.so
auth        required      pam_group.so no_warn group=admin,wheel ruser root_only fail_safe
account     required      pam_permit.so
account     required      pam_opendirectory.so no_check_shell
password    required      pam_opendirectory.so
session     required      pam_launchd.so
----

[source,bash]
----
/etc/pam.d/login
# login: auth account password session
auth        sufficient    pam_smartcard.so
auth        optional      pam_krb5.so use_kcminit
auth        optional      pam_ntlm.so try_first_pass
auth        optional      pam_mount.so try_first_pass
auth        required      pam_opendirectory.so try_first_pass
auth        required      pam_deny.so
account     required      pam_nologin.so
account     required      pam_opendirectory.so
password    required      pam_opendirectory.so
session     required      pam_launchd.so
session     required      pam_uwtmp.so
session     optional      pam_mount.so
----

[discrete]
==== Screen Sharing and Screen Recording
macOS will disable support for TouchID, Watch, or Smartcard authentication when being watched or recorded. This can cause certain portions of the system to not recognize your smartcard.

In Unified Logging you'll notice an entry such as
[source,bash]
----
2022-07-14 16:45:46.880038-0400 0x2F97 Info 0xC8D2 1600 SecurityAgent: (SecurityAgent) [com.apple.Authorization:SecurityAgent] Screen is being watched, no Touch ID, Watch or SmartCard support is allowed
----
This can be remediated by writing the preference domain com.apple.authorization with the key ignoreARD.

`defaults write com.apple.Authorization ignoreARD -bool true`

Or applied system wide with a configuration profile named `com.apple.security.authorization.mobileconfig` in the project's `includes` folder.
[source,xml]
----
<key>PayloadType</key>
<string>com.apple.security.authorization</string>
<key>ignoreArd</key>
<true/>
----

# macOS Security Compliance Project: Restrict Membership in the Admin Group to Documented and Authorized Accounts

Membership in the admin group _MUST_ be restricted to only those accounts that have been documented and explicitly authorized to receive privileged access.

Every account granted membership in the admin group increases the attack surface available to an adversary who compromises that account, and undocumented or unauthorized admin accounts complicate the organization's ability to audit who holds elevated privileges on the system. Any account discovered in the admin group that is not on the organization's documented list of authorized administrators _MUST_ be removed or formally documented and approved.

This check evaluates effective (computed) group membership rather than only the admin group's direct membership list, so an account that inherits admin privilege through a nested group, or through a directory service such as Active Directory, is also evaluated against the documented list.

## Check

```
found=$(for u in $(/usr/bin/dscl . -list /Users UniqueID | /usr/bin/awk '$2 > 500 {print $1}'); do
  /usr/bin/dsmemberutil checkmembership -U "$u" -G admin 2> /dev/null | /usr/bin/grep -q "is a member" && echo "$u"
done | /usr/bin/grep -vE "$ODV")

if [[ -z "$found" ]]; then
  echo "0"
else
  echo "Undocumented admin accounts found: $found"
fi
```

# macOS Security Compliance Project: Disable Airplay Receiver

Airplay Receiver allows you to send content from another Apple device to be displayed on the screen as it's being played from your other device.

Support for Airplay Receiver is non-essential and _MUST_ be disabled.

The information system _MUST_ be configured to provide only essential capabilities.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowAirPlayIncomingRequests")) == false && s.objectIsForcedForKey("allowAirPlayIncomingRequests")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowAirPlayIncomingRequests: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Prevent Apple Watch from Terminating a Session Lock

Apple Watches are not an approved authenticator and their use _MUST_ be disabled.

Disabling Apple watches is a necessary step to ensuring that the information system retains a session lock until the user reestablishes access using an authorized identification and authentication procedures.

NOTE: Unlocking the system with an Apple Watch is not an approved authenticator for US Federal Government usage as it has not been verified to meet the strength requirements outlined in NIST SP 800-63.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowAutoUnlock")) == false && s.objectIsForcedForKey("allowAutoUnlock")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowAutoUnlock: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable Unattended or Automatic Logon to the System

Automatic logon _MUST_ be disabled.

When automatic logons are enabled, the default user account is automatically logged on at boot time without prompting the user for a password. Even if the screen is later locked, a malicious user would be able to reboot the computer and find it already logged in. Disabling automatic logons mitigates this risk.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.loginwindow')\
.objectForKey('com.apple.login.mcx.DisableAutoLoginClient').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - com.apple.login.mcx.DisableAutoLoginClient: true
  PayloadType: com.apple.loginwindow
```

# macOS Security Compliance Project: Enforce Auto Logout After $ODV Seconds of Inactivity

Auto logout _MUST_ be configured to automatically terminate a user session and log out the after $ODV seconds of inactivity.

NOTE:The maximum that macOS can be configured for autologoff is $ODV seconds.

[IMPORTANT]
====
The automatic logout may cause disruptions to an organization's workflow and/or loss of data. Information System Security Officers (ISSOs) are advised to first fully weigh the potential risks posed to their organization before opting to disable the automatic logout setting.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('.GlobalPreferences')\
.objectForKey('com.apple.autologout.AutoLogOutDelay').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - com.apple.autologout.AutoLogOutDelay: $ODV
  PayloadType: .GlobalPreferences
```

# macOS Security Compliance Project: Disable rollback of Background Security Improvements using DDM.

The ability for the user to roll back Background Security Improvements _MUST_ be disabled.

## Check

```
/usr/bin/plutil -convert json /var/db/softwareupdate/SoftwareUpdateDDMStatePersistence.plist -o - | /usr/bin/jq --raw-output .'SUCorePersistedStatePolicyFields.SUCoreDDMDeclarationGlobalSettings.enableRapidSecurityResponseRollback'
```

# macOS Security Compliance Project: Disable TouchID/OpticID for Unlocking the Device

TouchID and OpticID enables the ability to unlock an Apple device with a user's fingerprint or iris.

TouchID _MUST_ be disabled for "Unlocking your Mac" on all macOS devices that are capable of using Touch ID. OpticID _MUST_ be disabled for "Unlocking your device" on all devices that are capable of using OpticID.

The system _MUST_ remain locked until the user establishes access using an authorized identification and authentication method.

NOTE: TouchID and OpticID is not an approved biometric authenticator for US Federal Government usage as it has not been verified to meet the strength requirements outlined in NIST SP 800-63.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowFingerprintForUnlock")) == false && s.objectIsForcedForKey("allowFingerprintForUnlock")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowFingerprintForUnlock: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable Bluetooth When no Approved Device is Connected

The macOS system _MUST_ be configured to disable Bluetooth unless there is an approved device connected.

[IMPORTANT]
====
Information System Security Officers (ISSOs) may make the risk-based decision not to disable Bluetooth, so as to maintain necessary functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.MCXBluetooth')\
.objectForKey('DisableBluetooth').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - com.apple.MCXBluetooth:
      DisableBluetooth: true
  PayloadType: com.apple.ManagedClient.preferences
```

# macOS Security Compliance Project: Disable the Bluetooth System Settings Pane

The Bluetooth System Setting pane _MUST_ be disabled to prevent access to the bluetooth configuration.

## Check

```
/usr/bin/profiles show -output stdout-xml | /usr/bin/xmllint --xpath '//key[text()="DisabledSystemSettings"]/following-sibling::*[1]' - | /usr/bin/grep -c com.apple.BluetoothSettings
```

## Configuration profile

```
- PayloadContent:
  - DisabledSystemSettings:
    - com.apple.BluetoothSettings
  PayloadType: com.apple.systempreferences
```

# macOS Security Compliance Project: Disable Bluetooth Sharing

Bluetooth Sharing _MUST_ be disabled.

Bluetooth Sharing allows users to wirelessly transmit files between the macOS and Bluetooth-enabled devices, including personally owned cellphones and tablets. A malicious user might introduce viruses or malware onto the system or extract sensitive files via Bluetooth Sharing. When Bluetooth Sharing is disabled, this risk is mitigated.

[NOTE]
====
The check and fix are for the last logged in user. To get the last logged in user, run the following.
[source,bash]
----
CURRENT_USER=$( /usr/bin/defaults read /Library/Preferences/com.apple.loginwindow lastUserName )
----
====

## Check

```
/usr/bin/sudo -u "$CURRENT_USER" /usr/bin/defaults -currentHost read com.apple.Bluetooth PrefKeyServicesEnabled
```

## Fix

```
/usr/bin/sudo -u "$CURRENT_USER" /usr/bin/defaults -currentHost write com.apple.Bluetooth PrefKeyServicesEnabled -bool false
```

# macOS Security Compliance Project: Disable Content Caching Service

Content caching _MUST_ be disabled.

Content caching is a macOS service that helps reduce Internet data usage and speed up software installation on Mac computers. It is not recommended for devices furnished to employees to act as a caching server.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowContentCaching")) == false && s.objectIsForcedForKey("allowContentCaching")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowContentCaching: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Enforce Critical Security Updates to be Installed

Ensure that security updates are installed as soon as they are available from Apple.

## Check

```
/usr/bin/plutil -convert json /var/db/softwareupdate/SoftwareUpdateDDMStatePersistence.plist -o - | /usr/bin/jq --raw-output .'SUCorePersistedStatePolicyFields.SUCoreDDMDeclarationGlobalSettings.automaticallyInstallSystemAndSecurityUpdates'
```

# macOS Security Compliance Project: Disable Sending Diagnostic and Usage Data to Apple

The ability to submit diagnostic data to Apple _MUST_ be disabled.

The information system _MUST_ be configured to provide only essential capabilities. Disabling the submission of diagnostic and usage information will mitigate the risk of unwanted data being sent to Apple.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s1 = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.SubmitDiagInfo"); var s2 = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); var v1 = ObjC.unwrap(s1.objectForKey("AutoSubmit")); var v2 = ObjC.unwrap(s2.objectForKey("allowDiagnosticSubmission")); var f1 = s1.objectIsForcedForKey("AutoSubmit"); var f2 = s2.objectIsForcedForKey("allowDiagnosticSubmission"); (v1 == false && v2 == false && f1 && f2) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - AutoSubmit: false
  PayloadType: com.apple.SubmitDiagInfo
- PayloadContent:
  - allowDiagnosticSubmission: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable External Intelligence Integrations

The external intelligence integration feature of Apple Intelligence allows information to be downloaded from the device and processed by an external application in the cloud.

Integration with external intelligence systems _MUST_ be disabled unless approved by the organization. Disabling external intelligence integration will mitigate the risk of data being sent to unapproved third party.

The information system _MUST_ be configured to provide only essential capabilities.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowExternalIntelligenceIntegrations")) == false && s.objectIsForcedForKey("allowExternalIntelligenceIntegrations")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowExternalIntelligenceIntegrations: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable External Intelligence Integration Sign In

The ability to sign into an external intelligence systems _MUST_ be disabled unless approved by the organization. Disabling external intelligence integration will mitigate the risk of data being sent to unapproved third party.

The information system _MUST_ be configured to provide only essential capabilities.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowExternalIntelligenceIntegrationsSignIn")) == false && s.objectIsForcedForKey("allowExternalIntelligenceIntegrationsSignIn")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowExternalIntelligenceIntegrationsSignIn: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Enforce FileVault

FileVault _MUST_ be enabled.

On Mac computers with Apple silicon or the Apple T2 Security Chip, internal storage is encrypted by default. Enabling FileVault provides additional protection by requiring an authorized user's credentials or a valid recovery key to unlock the data volume during the boot process.

When FileVault is enabled, the volume encryption key is protected by both the hardware UID and the user's credentials. This protects data at rest against unauthorized access if the device is lost, stolen, or otherwise removed from a controlled area.

NOTE: See the FileVault supplemental guidance for implementation and recovery-key escrow requirements.

## Check

```
dontAllowDisable=$(/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.MCX')\
.objectForKey('dontAllowFDEDisable').js
EOS
)
fileVault=$(/usr/bin/fdesetup status | /usr/bin/grep -c "FileVault is On.")
if [[ "$dontAllowDisable" == "true" ]] && [[ "$fileVault" == 1 ]]; then
  echo "1"
else
  echo "0"
fi
```

## Configuration profile

```
- PayloadContent:
  - dontAllowFDEDisable: true
  PayloadType: com.apple.MCX
```

# macOS Security Compliance Project: Disable Find My Service

The Find My service _MUST_ be disabled.

A device management solution _MUST_ be used to carry out remote locking and wiping instead of Apple's Find My service.

Apple's Find My service uses a personal AppleID for authentication. Organizations should rely on MDM solutions, which have much more secure authentication requirements, to perform remote lock and remote wipe.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s1 = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); var s2 = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.icloud.managed"); var v1 = ObjC.unwrap(s1.objectForKey("allowFindMyDevice")); var v2 = ObjC.unwrap(s1.objectForKey("allowFindMyFriends")); var v3 = ObjC.unwrap(s2.objectForKey("DisableFMMiCloudSetting")); var f1 = s1.objectIsForcedForKey("allowFindMyDevice"); var f2 = s1.objectIsForcedForKey("allowFindMyFriends"); var f3 = s2.objectIsForcedForKey("DisableFMMiCloudSetting"); (v1 == false && v2 == false && v3 == true && f1 && f2 && f3) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowFindMyDevice: false
  - allowFindMyFriends: false
  PayloadType: com.apple.applicationaccess
- PayloadContent:
  - DisableFMMiCloudSetting: true
  PayloadType: com.apple.icloud.managed
```

# macOS Security Compliance Project: Enable macOS Application Firewall

The macOS Application Firewall is the built-in firewall that comes with macOS, and it _MUST_ be enabled.

When the macOS Application Firewall is enabled, the flow of information within the information system and between interconnected systems will be controlled by approved authorizations.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.security.firewall')\
.objectForKey('EnableFirewall').js
EOS
```

## Fix

```
/usr/bin/defaults write /Library/Preferences/com.apple.alf globalstate -int 1
```

## Configuration profile

```
- PayloadContent:
  - EnableFirewall: true
  PayloadType: com.apple.security.firewall
```

# macOS Security Compliance Project: Enable Firewall Stealth Mode

Firewall Stealth Mode _MUST_ be enabled.

When stealth mode is enabled, the Mac will not respond to any probing requests, and only requests from authorized applications will still be authorized.

[IMPORTANT]
====
Enabling firewall stealth mode may prevent certain remote mechanisms used for maintenance and compliance scanning from properly functioning. Information System Security Officers (ISSOs) are advised to first fully weigh the potential risks posed to their organization before opting not to enable stealth mode.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.security.firewall')\
.objectForKey('EnableStealthMode').js
EOS
```

## Fix

```
/usr/bin/defaults write /Library/Preferences/com.apple.alf stealthenabled -int 1
```

## Configuration profile

```
- PayloadContent:
  - EnableStealthMode: true
  - EnableFirewall: true
  PayloadType: com.apple.security.firewall
```

# macOS Security Compliance Project: Apply Gatekeeper Settings to Block Applications from Unidentified Developers

The information system implements cryptographic mechanisms to authenticate software prior to installation.

Gatekeeper settings must be configured correctly to only allow the system to run applications downloaded from the Mac App Store or applications signed with a valid Apple Developer ID code. Administrator users will still have the option to override these settings on a per-app basis. Gatekeeper is a security feature that ensures that applications must be digitally signed by an Apple-issued certificate in order to run. Digital signatures allow the macOS to verify that the application has not been modified by a malicious third party.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
function run() {
  let pref1 = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.systempolicy.control')\
.objectForKey('AllowIdentifiedDevelopers'))
  let pref2 = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.systempolicy.control')\
.objectForKey('EnableAssessment'))
  if ( pref1 == true && pref2 == true ) {
    return("true")
  } else {
    return("false")
  }
}
EOS
```

## Fix

```
/usr/sbin/spctl --global-enable; /usr/sbin/spctl --enable
```

## Configuration profile

```
- PayloadContent:
  - AllowIdentifiedDevelopers: true
  - EnableAssessment: true
  PayloadType: com.apple.systempolicy.control
```

# macOS Security Compliance Project: Configure Gatekeeper to Disallow End User Override

Gatekeeper _MUST_ be configured with a configuration profile to prevent normal users from overriding its settings.

If users are allowed to disable Gatekeeper or set it to a less restrictive setting, malware could be introduced into the system.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.systempolicy.managed"); (ObjC.unwrap(s.objectForKey("DisableOverride")) == true && s.objectIsForcedForKey("DisableOverride")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - DisableOverride: true
  PayloadType: com.apple.systempolicy.managed
```

# macOS Security Compliance Project: Disable Guest Access to Shared SMB Folders

Guest access to shared Server Message Block (SMB) folders _MUST_ be disabled.

Turning off guest access prevents anonymous users from accessing files shared via SMB.

## Check

```
/usr/sbin/sysadminctl -smbGuestAccess status 2>&1 | /usr/bin/grep -c "SMB guest access disabled"
```

## Fix

```
/usr/sbin/sysadminctl -smbGuestAccess off
```

# macOS Security Compliance Project: Disable the Guest Account

Guest access _MUST_ be disabled.

Turning off guest access prevents anonymous users from accessing files.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
function run() {
  let pref1 = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.MCX')\
.objectForKey('DisableGuestAccount'))
  let pref2 = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.MCX')\
.objectForKey('EnableGuestAccount'))
  if ( pref1 == true && pref2 == false ) {
    return("true")
  } else {
    return("false")
  }
}
EOS
```

## Configuration profile

```
- PayloadContent:
  - DisableGuestAccount: true
  - EnableGuestAccount: false
  PayloadType: com.apple.MCX
```

# macOS Security Compliance Project: Disable Hot Corners

Hot corners _MUST_ be disabled.

The information system conceals, via the session lock, information previously visible on the display with a publicly viewable image. Although hot corners can be used to initiate a session lock or to launch useful applications, they can also be configured to disable an automatic session lock from initiating. Such a configuration introduces the risk that a user might forget to manually lock the screen before stepping away from the computer.

## Check

```
/usr/bin/profiles -P -o stdout | /usr/bin/grep -Ec '"wvous-bl-corner" = 0|"wvous-br-corner" = 0|"wvous-tl-corner" = 0|"wvous-tr-corner" = 0'
```

## Configuration profile

```
- PayloadContent:
  - com.apple.dock:
      wvous-bl-corner: 0
      wvous-br-corner: 0
      wvous-tl-corner: 0
      wvous-tr-corner: 0
  PayloadType: com.apple.ManagedClient.preferences
```

# macOS Security Compliance Project: Secure Hot Corners

Hot corners _MUST_ be secured.

The information system conceals, via the session lock, information previously visible on the display with a publicly viewable image. Although hot corners can be used to initiate a session lock or to launch useful applications, they can also be configured to disable an automatic session lock from initiating. Such a configuration introduces the risk that a user might forget to manually lock the screen before stepping away from the computer.

[NOTE]
====
The check and fix are for the last logged in user. To get the last logged in user, run the following.
[source,bash]
----
CURRENT_USER=$( /usr/bin/defaults read /Library/Preferences/com.apple.loginwindow lastUserName )
----
====

## Check

```
bl_corner="$(/usr/bin/defaults read /Users/"$CURRENT_USER"/Library/Preferences/com.apple.dock wvous-bl-corner 2>/dev/null)"
tl_corner="$(/usr/bin/defaults read /Users/"$CURRENT_USER"/Library/Preferences/com.apple.dock wvous-tl-corner 2>/dev/null)"
tr_corner="$(/usr/bin/defaults read /Users/"$CURRENT_USER"/Library/Preferences/com.apple.dock wvous-tr-corner 2>/dev/null)"
br_corner="$(/usr/bin/defaults read /Users/"$CURRENT_USER"/Library/Preferences/com.apple.dock wvous-br-corner 2>/dev/null)"

if [[ "$bl_corner" != "6" ]] && [[ "$tl_corner" != "6" ]] && [[ "$tr_corner" != "6" ]] && [[ "$br_corner" != "6" ]]; then
  echo "0"
fi
```

## Fix

```
/usr/bin/sudo -u "$CURRENT_USER" /usr/bin/defaults delete /Users/"$CURRENT_USER"/Library/Preferences/com.apple.dock wvous-bl-corner 2>/dev/null
/usr/bin/sudo -u "$CURRENT_USER" /usr/bin/defaults delete /Users/"$CURRENT_USER"/Library/Preferences/com.apple.dock wvous-tl-corner 2>/dev/null
/usr/bin/sudo -u "$CURRENT_USER" /usr/bin/defaults delete /Users/"$CURRENT_USER"/Library/Preferences/com.apple.dock wvous-tr-corner 2>/dev/null
/usr/bin/sudo -u "$CURRENT_USER" /usr/bin/defaults delete /Users/"$CURRENT_USER"/Library/Preferences/com.apple.dock wvous-br-corner 2>/dev/null
```

# macOS Security Compliance Project: Disable Sending Audio Recordings and Transcripts to Apple

The ability for Apple to store and review audio of your audio recordings and transcripts of your vocal shortcuts and voice control interactions _MUST_ be disabled. This will disable "Improve Assistive Voice Features" in Privacy & Security within System Settings.

The information system _MUST_ be configured to provide only essential capabilities. Disabling the submission of this information will mitigate the risk of unwanted data being sent to Apple.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.Accessibility"); (ObjC.unwrap(s.objectForKey("AXSAudioDonationSiriImprovementEnabled")) == false && s.objectIsForcedForKey("AXSAudioDonationSiriImprovementEnabled")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - AXSAudioDonationSiriImprovementEnabled: false
  PayloadType: com.apple.Accessibility
```

# macOS Security Compliance Project: Disable Improve Search Information to Apple

Sending data to Apple to help improve search _MUST_ be disabled. This will disable "Improve Search" within Spotlight in System Settings.

The information system _MUST_ be configured to provide only essential capabilities. Disabling the submission of search data will mitigate the risk of unwanted data being sent to Apple.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.assistant.support"); var v = ObjC.unwrap(s.objectForKey("Search Queries Data Sharing Status")); (v == 2 && s.objectIsForcedForKey("Search Queries Data Sharing Status")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - Search Queries Data Sharing Status: 2
  PayloadType: com.apple.assistant.support
```

# macOS Security Compliance Project: Disable Improve Siri and Dictation Information to Apple

The ability for Apple to store and review audio of your Siri and Dictation interactions _MUST_ be disabled.

The information system _MUST_ be configured to provide only essential capabilities. Disabling the submission of Siri and Dictation information will mitigate the risk of unwanted data being sent to Apple.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.assistant.support')\
.objectForKey('Siri Data Sharing Opt-In Status').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - Siri Data Sharing Opt-In Status: 2
  PayloadType: com.apple.assistant.support
```

# macOS Security Compliance Project: Enforce macOS Updates are Automatically Installed

Software Update _MUST_ be configured to enforce automatic installation of macOS updates is enabled.

## Check

```
/usr/bin/plutil -convert json /var/db/softwareupdate/SoftwareUpdateDDMStatePersistence.plist -o - | /usr/bin/jq --raw-output .'SUCorePersistedStatePolicyFields.SUCoreDDMDeclarationGlobalSettings.automaticallyInstallOSUpdates'
```

# macOS Security Compliance Project: Disable the Internet Accounts System Preference Pane

The Internet Accounts System Setting _MUST_ be disabled to prevent the addition of unauthorized internet accounts.

[IMPORTANT]
====
Some organizations may allow the use and configuration of the built-in Mail.app, Calendar.app, and Contacts.app for organizational communication. Information System Security Officers (ISSOs) may make the risk-based decision not to disable the Internet Accounts System Preference pane to avoid losing this functionality, but they are advised to first fully weigh the potential risks posed to their organization.
====

## Check

```
/usr/bin/profiles show -output stdout-xml | /usr/bin/xmllint --xpath '//key[text()="DisabledSystemSettings"]/following-sibling::*[1]' - | /usr/bin/grep -c com.apple.Internet-Accounts-Settings.extension
```

## Configuration profile

```
- PayloadContent:
  - DisabledSystemSettings:
    - com.apple.Internet-Accounts-Settings.extension
  PayloadType: com.apple.systempreferences
```

# macOS Security Compliance Project: Disable Internet Sharing

If the system does not require Internet sharing, support for it is non-essential and _MUST_ be disabled.

The information system _MUST_ be configured to provide only essential capabilities. Disabling Internet sharing helps prevent the unauthorized connection of devices, unauthorized transfer of information, and unauthorized tunneling.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.MCX"); (ObjC.unwrap(s.objectForKey("forceInternetSharingOff")) == true && s.objectIsForcedForKey("forceInternetSharingOff")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - forceInternetSharingOff: true
  PayloadType: com.apple.MCX
```

# macOS Security Compliance Project: Disable Location Services

Location Services _MUST_ be disabled.

The information system _MUST_ be configured to provide only essential capabilities.  Disabling Location Services helps prevent the unauthorized connection of devices, unauthorized transfer of information, and unauthorized tunneling.

## Check

```
/usr/bin/sudo -u _locationd /usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.locationd')\
.objectForKey('LocationServicesEnabled').js
EOS
```

## Fix

```
/usr/bin/defaults write /var/db/locationd/Library/Preferences/ByHost/com.apple.locationd LocationServicesEnabled -bool false;
pid=$(/bin/launchctl list | /usr/bin/awk '/com.apple.locationd/ { print $1 }')
kill -9 $pid
```

# macOS Security Compliance Project: Enable Location Services

Location Services _MUST_ be enabled.

## Check

```
/usr/bin/sudo -u _locationd /usr/bin/osascript -l JavaScript << EOS
ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.locationd')\
.objectForKey('LocationServicesEnabled')) == true ? "true" : "false"
EOS
```

## Fix

```
/usr/bin/defaults write /var/db/locationd/Library/Preferences/ByHost/com.apple.locationd LocationServicesEnabled -bool true;
pid=$(/bin/launchctl list | /usr/bin/awk '/com.apple.locationd/ { print $1 }')
kill -9 $pid
```

# macOS Security Compliance Project: Ensure Location Services Is In the Menu Bar

Location Services menu item _MUST_ be enabled.

## Check

```
/usr/bin/defaults read /Library/Preferences/com.apple.locationmenu.plist ShowSystemServices
```

## Fix

```
/usr/bin/defaults write /Library/Preferences/com.apple.locationmenu.plist ShowSystemServices -bool true
```

# macOS Security Compliance Project: Configure Login Window to Show A Custom Message

The login window _MUST_ be configured to show a custom access warning message.

## Check

```
/usr/bin/printf %s "$(/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.loginwindow')\
.objectForKey('LoginwindowText').js
EOS
)" | /usr/bin/base64
```

## Configuration profile

```
- PayloadContent:
  - LoginwindowText: $ODV
  PayloadType: com.apple.loginwindow
```

# macOS Security Compliance Project: Configure Login Window to Prompt for Username and Password

The login window _MUST_ be configured to prompt all users for both a username and a password.

By default, the system displays a list of known users on the login window, which can make it easier for a malicious user to gain access to someone else's account. Requiring users to type in both their username and password mitigates the risk of unauthorized users gaining access to the information system.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.loginwindow')\
.objectForKey('SHOWFULLNAME').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - SHOWFULLNAME: true
  PayloadType: com.apple.loginwindow
```

# macOS Security Compliance Project: Disable Media Sharing

Media sharing _MUST_ be disabled.

When Media Sharing is enabled, the computer starts a network listening service that shares the contents of the user's music collection with other users in the same subnet.

The information system _MUST_ be configured to provide only essential capabilities. Disabling Media Sharing helps prevent the unauthorized connection of devices and the unauthorized transfer of information. Disabling Media Sharing mitigates this risk.

Note: On macOS versions prior to 15, the Media Sharing settings panel may still allow you to check "Home Sharing" and "Share media with guests," but the service itself will not be activated.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowMediaSharingModification")) == false && s.objectIsForcedForKey("allowMediaSharingModification")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowMediaSharingModification: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable Password Hints

Password hints _MUST_ be disabled.

Password hints leak information about passwords that are currently in use and can lead to loss of confidentiality.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.loginwindow')\
.objectForKey('RetriesUntilHint').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - RetriesUntilHint: 0
  PayloadType: com.apple.loginwindow
```

# macOS Security Compliance Project: Disable Personalized Advertising

Ad tracking and targeted ads _MUST_ be disabled.

The information system _MUST_ be configured to provide only essential capabilities. Disabling ad tracking ensures that applications and advertisers are unable to track users' interests and deliver targeted advertisements.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess"); (ObjC.unwrap(s.objectForKey("allowApplePersonalizedAdvertising")) == false && s.objectIsForcedForKey("allowApplePersonalizedAdvertising")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowApplePersonalizedAdvertising: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Disable Printer Sharing

Printer Sharing _MUST_ be disabled.

## Check

```
/usr/sbin/cupsctl | /usr/bin/grep -c "_share_printers=0"
```

## Fix

```
/usr/sbin/cupsctl --no-share-printers
/usr/bin/lpstat -p | awk '{print $2}'| /usr/bin/xargs -I{} lpadmin -p {} -o printer-is-shared=false
```

# macOS Security Compliance Project: Disable Remote Apple Events

If the system does not require Remote Apple Events, support for Apple Remote Events is non-essential and _MUST_ be disabled.

The information system _MUST_ be configured to provide only essential capabilities. Disabling Remote Apple Events helps prevent the unauthorized connection of devices, the unauthorized transfer of information, and unauthorized tunneling.

## Check

```
/bin/launchctl print-disabled system | /usr/bin/grep -c '"com.apple.AEServer" => disabled'
```

## Fix

```
/usr/sbin/systemsetup -setremoteappleevents off
/bin/launchctl disable system/com.apple.AEServer
```

# macOS Security Compliance Project: Disable Remote Management

Remote Management _MUST_ be disabled.

## Check

```
/usr/libexec/mdmclient QuerySecurityInfo 2>/dev/null | /usr/bin/grep -c "RemoteDesktopEnabled = 0"
```

## Fix

```
/System/Library/CoreServices/RemoteManagement/ARDAgent.app/Contents/Resources/kickstart -deactivate -stop
```

# macOS Security Compliance Project: Disable Screen Sharing and Apple Remote Desktop

Support for both Screen Sharing and Apple Remote Desktop (ARD) is non-essential and _MUST_ be disabled.

The information system _MUST_ be configured to provide only essential capabilities. Disabling screen sharing and ARD helps prevent the unauthorized connection of devices, the unauthorized transfer of information, and unauthorized tunneling.

## Check

```
result="FAIL"
enabled=$(/bin/launchctl print-disabled system | /usr/bin/grep '"com.apple.screensharing" => enabled')
running=$(/bin/launchctl print system/com.apple.screensharing 2>/dev/null)

if [[ -z "$running" ]] && [[ -z "$enabled" ]]; then
  result="PASS"
elif [[ -n "$running" ]]; then
  result="${result}  RUNNING"
elif [[ -n "$enabled" ]]; then
  result="${result}  ENABLED"
fi
echo $result
```

## Fix

```
/bin/launchctl disable system/com.apple.screensharing
```

# macOS Security Compliance Project: Enforce Session Lock After Screen Saver is Started

A screen saver _MUST_ be enabled and the system _MUST_ be configured to require a password to unlock once the screensaver has been on for a maximum of $ODV seconds.

An unattended system with an excessive grace period is vulnerable to a malicious user.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
function run() {
  let delay = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.screensaver')\
.objectForKey('askForPasswordDelay'))
  if ( delay <= $ODV ) {
    return("true")
  } else {
    return("false")
  }
}
EOS
```

## Configuration profile

```
- PayloadContent:
  - askForPasswordDelay: $ODV
  PayloadType: com.apple.screensaver
```

# macOS Security Compliance Project: Enforce Screen Saver Password

Users _MUST_ authenticate when unlocking the screen saver.

The screen saver acts as a session lock and prevents unauthorized users from accessing the current user's account.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.screensaver')\
.objectForKey('askForPassword').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - askForPassword: true
  PayloadType: com.apple.screensaver
```

# macOS Security Compliance Project: Enforce Screen Saver Timeout

The screen saver timeout _MUST_ be set to $ODV seconds or a shorter length of time.

This rule ensures that a full session lock is triggered within no more than $ODV seconds of inactivity.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
function run() {
  let timeout = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.screensaver')\
.objectForKey('idleTime'))
  if ( timeout <= $ODV ) {
    return("true")
  } else {
    return("false")
  }
}
EOS
```

## Configuration profile

```
- PayloadContent:
  - idleTime: $ODV
  PayloadType: com.apple.screensaver
```

# macOS Security Compliance Project: Disable Siri AI

Support for Siri and Siri AI is non-essential and _MUST_ be disabled to prevent organizational data from being synchronized to Apple servers.

Apple's Siri service does not provide an organization with enough control over the storage and access of data, and, therefore, automated synchronization _MUST_ be controlled by an organization approved service. Apple Intelligence features such as Siri AI that use off device AI _MUST_ be disabled.

The information system _MUST_ be configured to provide only essential capabilities.

[NOTE]
=====
Apple officially supports installation through DDM of this configuration, however installation using a mobileconfig profile with the domain of com.apple.ironwood.support with the key allowSiri3489 will also block the use of SiriAI.
=====

[NOTE]
=====
Disabling the use of SiriAI may also disable the use of other Apple Intelligence features that use SiriAI.
=====

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.ironwood.support"); (ObjC.unwrap(s.objectForKey("allowSiri3489")) == false && s.objectIsForcedForKey("allowSiri3489")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowSiri3489: false
  PayloadType: com.apple.ironwood.support
```

# macOS Security Compliance Project: Disable Siri

Support for Siri is non-essential and _MUST_ be disabled to prevent organizational data from being synchronized to Apple servers.

Apple's Siri service does not provide an organization with enough control over the storage and access of data, and, therefore, automated synchronization _MUST_ be controlled by an organization approved service.

The information system _MUST_ be configured to provide only essential capabilities.

[NOTE]
=====
Disabling the use of Siri also disables the use of Siri AI and other Apple Intelligence features that use Siri.
=====

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.ironwood.support"); (ObjC.unwrap(s.objectForKey("Assistant Allowed")) == false && s.objectIsForcedForKey("Assistant Allowed")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - allowAssistant: false
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Ensure Siri Listen For is Disabled

Siri has the ability to listen for "Hey Siri" or "Siri". Listen for _MUST_ be disabled.

## Check

```
/usr/bin/sudo /usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.Siri')\
.objectForKey('VoiceTriggerUserEnabled').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - VoiceTriggerUserEnabled: false
  PayloadType: com.apple.Siri
```

# macOS Security Compliance Project: Disable the System Settings Pane for Siri

The System Settings pane for Siri _MUST_ be hidden.

Hiding the System Settings pane prevents the users from configuring Siri.

NOTE: On macOS 15 and later, disabling the Siri System Settings pane blocks the user from opting into Apple Intelligence.

## Check

```
/usr/bin/profiles show -output stdout-xml | /usr/bin/xmllint --xpath '//key[text()="DisabledSystemSettings"]/following-sibling::*[1]' - | /usr/bin/grep -c com.apple.Siri-Settings.extension
```

## Configuration profile

```
- PayloadContent:
  - DisabledSystemSettings:
    - com.apple.Siri-Settings.extension
  PayloadType: com.apple.systempreferences
```

# macOS Security Compliance Project: Disable Server Message Block Sharing

Support for Server Message Block (SMB) file sharing is non-essential and _MUST_ be disabled.

The information system _MUST_ be configured to provide only essential capabilities.

## Check

```
/bin/launchctl print-disabled system | /usr/bin/grep -c '"com.apple.smbd" => disabled'
```

## Fix

```
/bin/launchctl disable system/com.apple.smbd
```

# macOS Security Compliance Project: Enforce Software Update App Update Updates Automatically

Software Update _MUST_ be configured to enforce automatic updates of App Updates is enabled.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.SoftwareUpdate')\
.objectForKey('AutomaticallyInstallAppUpdates').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - AutomaticallyInstallAppUpdates: true
  PayloadType: com.apple.SoftwareUpdate
```

# macOS Security Compliance Project: Enforce Software Update Downloads Updates Automatically

Software Update _MUST_ be configured to enforce automatic downloads of updates is enabled.

## Check

```
/usr/bin/plutil -convert json /var/db/softwareupdate/SoftwareUpdateDDMStatePersistence.plist -o - | /usr/bin/jq --raw-output .'SUCorePersistedStatePolicyFields.SUCoreDDMDeclarationGlobalSettings.automaticallyDownload'
```

# macOS Security Compliance Project: Enforce Software Update Automatically

Software Update _MUST_ be configured to enforce automatic update is enabled.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.SoftwareUpdate')\
.objectForKey('AutomaticCheckEnabled').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - AutomaticCheckEnabled: true
  PayloadType: com.apple.SoftwareUpdate
```

# macOS Security Compliance Project: Ensure Software Update is Updated and Current

Make sure Software Update is updated and current.

link:https://support.apple.com/en-us/108382[Update macOS on Mac] or if enrolled in an MDM consult your MDM's documentation for automated methods.

## Check

```
softwareupdate_date_epoch=$(/bin/date -j -f "%Y-%m-%d" "$(/usr/bin/defaults read /Library/Preferences/com.apple.SoftwareUpdate.plist LastFullSuccessfulDate | /usr/bin/awk '{print $1}')" "+%s")
thirty_days_epoch=$(/bin/date -v -$ODV "+%s")
if [[ $softwareupdate_date_epoch -lt $thirty_days_epoch ]]; then
  /bin/echo "0"
else
  /bin/echo "1"
fi
```

## Fix

```
/usr/sbin/softwareupdate -i -a
```

# macOS Security Compliance Project: Disable SSH Server for Remote Access Sessions

SSH service _MUST_ be disabled for remote access.

## Check

```
result="FAIL"
enabled=$(/bin/launchctl print-disabled system | /usr/bin/grep '"com.openssh.sshd" => enabled')
running=$(/bin/launchctl print system/com.openssh.sshd 2>/dev/null)

if [[ -z "$running" ]] && [[ -z "$enabled" ]]; then
  result="PASS"
elif [[ -n "$running" ]]; then
  result="${result}  RUNNING"
elif [[ -n "$enabled" ]]; then
  result="${result}  ENABLED"
fi
echo $result
```

## Fix

```
/usr/sbin/systemsetup -f -setremotelogin off >/dev/null
/bin/launchctl disable system/com.openssh.sshd
```

# macOS Security Compliance Project: Enable SSH Server for Remote Access Sessions

Remote access sessions _MUST_ use encrypted methods to protect unauthorized individuals from gaining access.

## Check

```
/bin/launchctl print-disabled system | /usr/bin/grep -c '"com.openssh.sshd" => enabled'
```

## Fix

```
/bin/launchctl enable system/com.openssh.sshd
```

# macOS Security Compliance Project: Require Administrator Password to Modify System-Wide Preferences

The system _MUST_ be configured to require an administrator password in order to modify the system-wide preferences in System Settings.

Some Preference Panes in System Settings contain settings that affect the entire system. Requiring a password to unlock these system-wide settings reduces the risk of a non-authorized user modifying system configurations.

## Check

```
authDBs=("system.preferences" "system.preferences.energysaver" "system.preferences.network" "system.preferences.printing" "system.preferences.sharing" "system.preferences.softwareupdate" "system.preferences.startupdisk" "system.preferences.timemachine")
result="1"
for section in ${authDBs[@]}; do
  if [[ $(/usr/bin/security -q authorizationdb read "$section" | /usr/bin/xmllint -xpath 'name(//*[contains(text(), "shared")]/following-sibling::*[1])' -) != "false" ]]; then
    result="0"
  fi
  if [[ $(/usr/bin/security -q authorizationdb read "$section" | /usr/bin/xmllint -xpath '//*[contains(text(), "group")]/following-sibling::*[1]/text()' - ) != "admin" ]]; then
    result="0"
  fi
  if [[ $(/usr/bin/security -q authorizationdb read "$section" | /usr/bin/xmllint -xpath 'name(//*[contains(text(), "authenticate-user")]/following-sibling::*[1])' -) != "true" ]]; then
    result="0"
  fi
  if [[ $(/usr/bin/security -q authorizationdb read "$section" | /usr/bin/xmllint -xpath 'name(//*[contains(text(), "session-owner")]/following-sibling::*[1])' -) != "false" ]]; then
    result="0"
  fi
done
echo $result
```

## Fix

```
authDBs=("system.preferences" "system.preferences.energysaver" "system.preferences.network" "system.preferences.printing" "system.preferences.sharing" "system.preferences.softwareupdate" "system.preferences.startupdisk" "system.preferences.timemachine")
tmpdir=$(/usr/bin/mktemp -d) || return 1
/bin/chmod 700 "$tmpdir"
for section in ${authDBs[@]}; do
  /usr/bin/security -q authorizationdb read "$section" > "$tmpdir/$section.plist"

  class_key_value=$(/usr/libexec/PlistBuddy -c "Print :class" "$tmpdir/$section.plist" 2>&1)
  if [[ "$class_key_value" == *"Does Not Exist"* ]]; then
    /usr/libexec/PlistBuddy -c "Add :class string user" "$tmpdir/$section.plist"
  else
    /usr/libexec/PlistBuddy -c "Set :class user" "$tmpdir/$section.plist"
  fi

  key_value=$(/usr/libexec/PlistBuddy -c "Print :shared" "$tmpdir/$section.plist" 2>&1)
  if [[ "$key_value" == *"Does Not Exist"* ]]; then
    /usr/libexec/PlistBuddy -c "Add :shared bool false" "$tmpdir/$section.plist"
  else
    /usr/libexec/PlistBuddy -c "Set :shared false" "$tmpdir/$section.plist"
  fi

  auth_user_key=$(/usr/libexec/PlistBuddy -c "Print :authenticate-user" "$tmpdir/$section.plist" 2>&1)
  if [[ "$auth_user_key" == *"Does Not Exist"* ]]; then
    /usr/libexec/PlistBuddy -c "Add :authenticate-user bool true" "$tmpdir/$section.plist"
  else
    /usr/libexec/PlistBuddy -c "Set :authenticate-user true" "$tmpdir/$section.plist"
  fi

  session_owner_key=$(/usr/libexec/PlistBuddy -c "Print :session-owner" "$tmpdir/$section.plist" 2>&1)
  if [[ "$session_owner_key" == *"Does Not Exist"* ]]; then
    /usr/libexec/PlistBuddy -c "Add :session-owner bool false" "$tmpdir/$section.plist"
  else
    /usr/libexec/PlistBuddy -c "Set :session-owner false" "$tmpdir/$section.plist"
  fi

  group_key=$(/usr/libexec/PlistBuddy -c "Print :group" "$tmpdir/$section.plist" 2>&1)
  if [[ "$group_key" == *"Does Not Exist"* ]]; then
    /usr/libexec/PlistBuddy -c "Add :group string admin" "$tmpdir/$section.plist"
  else
    /usr/libexec/PlistBuddy -c "Set :group admin" "$tmpdir/$section.plist"
  fi

  /usr/bin/security -q authorizationdb write "$section" < "$tmpdir/$section.plist"
done
/bin/rm -rf "$tmpdir"
```

# macOS Security Compliance Project: Configure Time Machine for Automatic Backups

Automatic backups _MUST_ be enabled when using Time Machine.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
function run() {
  let pref1 = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.TimeMachine')\
  .objectForKey('AutoBackup'))
  if ( pref1  == null ) {
    return("true")
  }  else if ( pref1 == 1 ) {
    return("true")
  }  else {
    return("false")
  }
}
EOS
```

## Configuration profile

```
- PayloadContent:
  - AutoBackup: true
  PayloadType: com.apple.TimeMachine
```

# macOS Security Compliance Project: Ensure Time Machine Volumes are Encrypted

Time Machine volumes _MUST_ be encrypted.

## Check

```
/usr/bin/defaults read /Library/Preferences/com.apple.TimeMachine.plist | /usr/bin/grep -c NotEncrypted
```

# macOS Security Compliance Project: Configure macOS to Use an Authorized Time Server

Approved time server _MUST_ be the only server configured for use.

This rule ensures the uniformity of time stamps for information systems with multiple system clocks and systems connected over a network.

NOTE: As of macOS 10.13 only one time server is supported.

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.MCX')\
.objectForKey('timeServer').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - timeServer: $ODV
  PayloadType: com.apple.MCX
```

# macOS Security Compliance Project: Enforce macOS Time Synchronization

Time synchronization _MUST_ be enforced on all networked systems.

This rule ensures the uniformity of time stamps for information systems with multiple system clocks and systems connected over a network.

## Check

```
/usr/bin/osascript -l JavaScript -e 'var s = $.NSUserDefaults.alloc.initWithSuiteName("com.apple.timed"); (ObjC.unwrap(s.objectForKey("TMAutomaticTimeOnlyEnabled")) == true && s.objectIsForcedForKey("TMAutomaticTimeOnlyEnabled")) ? "PASS" : "FAIL"'
```

## Configuration profile

```
- PayloadContent:
  - com.apple.timed:
      TMAutomaticTimeOnlyEnabled: true
  PayloadType: com.apple.ManagedClient.preferences
```

# macOS Security Compliance Project: Configure User Session Lock When a Smart Token is Removed

The screen lock _MUST_ be configured to initiate automatically when the smart token is removed from the system.

Session locks are temporary actions taken when users stop work and move away from the immediate vicinity of the information system but do not want to log out because of the temporary nature of their absences. While a session lock is not an acceptable substitute for logging out of an information system for longer periods of time, they prevent a malicious user from accessing the information system when a user has removed their smart token.

[IMPORTANT]
====
Information System Security Officers (ISSOs) may make the risk-based decision not to enforce a session lock when a smart token is removed, so as to maintain necessary workflow capabilities, but they are advised to first fully weigh the potential risks posed to their organization.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
$.NSUserDefaults.alloc.initWithSuiteName('com.apple.security.smartcard')\
.objectForKey('tokenRemovalAction').js
EOS
```

## Configuration profile

```
- PayloadContent:
  - tokenRemovalAction: 1
  PayloadType: com.apple.security.smartcard
```

# macOS Security Compliance Project: Disable the Touch ID System Settings Pane

The System Settings pane for Touch ID _MUST_ be disabled.

Disabling the System Settings pane prevents the users from configuring Touch ID.

## Check

```
/usr/bin/profiles show -output stdout-xml | /usr/bin/xmllint --xpath '//key[text()="DisabledSystemSettings"]/following-sibling::*[1]' - | /usr/bin/grep -c "com.apple.Touch-ID-Settings.extension"
```

## Configuration profile

```
- PayloadContent:
  - DisabledSystemSettings:
    - com.apple.Touch-ID-Settings.extension
  PayloadType: com.apple.systempreferences
```

# macOS Security Compliance Project: USB Devices Must be Authorized Before Allowing

USB devices connected to a Mac _MUST_ be authorized and USB devices _MUST_ not be allowed to connect while the device is locked.

[IMPORTANT]
====
This feature is removed if a smartcard is paired or smartcard attribute mapping is configured.
====

## Check

```
/usr/bin/osascript -l JavaScript << EOS
  function run() {
    let pref1 = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName('com.apple.applicationaccess')\
  .objectForKey('allowUSBRestrictedMode'))
    if ( pref1 == false ) {
      let forced = ObjC.unwrap($.NSUserDefaults.alloc.initWithSuiteName("com.apple.applicationaccess").objectIsForcedForKey("allowUSBRestrictedMode"))
      if ( forced == true ) {
        return("FAIL")
      } else {
        return("PASS")
      }
    } else {
      return("PASS")
    }
  }
EOS
```

## Configuration profile

```
- PayloadContent:
  - allowUSBRestrictedMode: true
  PayloadType: com.apple.applicationaccess
```

# macOS Security Compliance Project: Ensure Wake for Network Access Is Disabled

Wake for network access _MUST_ be disabled.

## Check

```
/usr/bin/pmset -g custom | /usr/bin/awk '/womp/ { sum+=$2 } END {print sum}'
```

## Fix

```
/usr/bin/pmset -a womp 0
```

# macOS Security Compliance Project: Disable the System Settings Pane for Wallet and Apple Pay

The System Settings pane for Wallet and Apple Pay _MUST_ be disabled.

Disabling the System Settings pane prevents the users from configuring Wallet and Apple Pay.

## Check

```
/usr/bin/profiles show -output stdout-xml | /usr/bin/xmllint --xpath '//key[text()="DisabledSystemSettings"]/following-sibling::*[1]' - | /usr/bin/grep -c "com.apple.WalletSettingsExtension"
```

## Configuration profile

```
- PayloadContent:
  - DisabledSystemSettings:
    - com.apple.WalletSettingsExtension
  PayloadType: com.apple.systempreferences
```

# macOS Security Compliance Project: Disable Wi-Fi Interface

The macOS system must be configured with Wi-Fi support software disabled if not connected to an authorized trusted network.

Allowing devices and users to connect to or from the system without first authenticating them allows untrusted access and can lead to a compromise or attack. Since wireless communications can be intercepted it is necessary to use encryption to protect the confidentiality of information in transit. Wireless technologies include for example  microwave packet radio (UHF/VHF) 802.11x and Bluetooth. Wireless networks use authentication protocols (e.g. EAP/TLS PEAP) which provide credential protection and mutual authentication.

NOTE: If the system requires Wi-Fi to connect to an authorized network, this is not applicable.

## Check

```
/usr/sbin/networksetup -listallnetworkservices | /usr/bin/grep -c "*Wi-Fi"
```

## Fix

```
/usr/sbin/networksetup -setnetworkserviceenabled "Wi-Fi" off
```

# macOS Security Compliance Project: Disable Wi-Fi When Connected to Ethernet

The macOS should be configured to automatically disable Wi-Fi when connected to ethernet.

The use of Wi-Fi to connect to unauthorized networks may facilitate the exfiltration of mission data. Therefore, wireless networking capabilities internally embedded within information system components should be disabled when not intended to be used.

NOTE: If the system requires Wi-Fi to connect to an authorized network, this is not applicable.

NOTE: The technology does not support this requirement. This is an applicable-does not meet finding.

# Santa: Custom Branding

Santa can display your organization's name or logo on every window it shows, so that users can tell who manages the machine and who to contact.
Branding is configured with three keys, all documented on the Configuration: Keys page: `BrandingCompanyName`, `BrandingCompanyLogo`, and `BrandingCompanyLogoDark`.

All three were added in Santa 2026.1.

When any of them is set, Santa adds a "Managed by:" footer to the bottom of all notification dialogs (e.g. execution blocked, file access blocked, network flow blocked).

### Company name

`BrandingCompanyName` is the simplest option: the name is shown as text.

```xml
<key>BrandingCompanyName</key>
<string>Acme Corporation</string>
```

### Company logo

`BrandingCompanyLogo` replaces the name with an image.
The image is scaled down to fit within 84x28 points, so a wide wordmark works better than a tall or square logo.
Supply the artwork at twice that size so that it stays sharp on a Retina display.

Only the `file://` and `data:` URL schemes are supported.
HTTP and HTTPS URLs are not, as Santa will not fetch a logo over the network:

```xml
<key>BrandingCompanyLogo</key>
<string>file:///Library/Application%20Support/Acme/logo.png</string>
```

If you use a `file://` URL, deploy the image alongside the profile and put it somewhere that is readable by all users.
Otherwise, embed the image directly in the profile with a `data:` URL:

```xml
<key>BrandingCompanyLogo</key>
<string>data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAKgAAAA4CAYAAAC...</string>
```

#### Dark mode

Santa's windows follow the user's appearance setting, so a single-color logo that reads well on a light background can disappear on a dark one.
`BrandingCompanyLogoDark` is used instead of `BrandingCompanyLogo` whenever the window is drawn in dark mode:

```xml
<key>BrandingCompanyLogo</key>
<string>file:///Library/Application%20Support/Acme/logo.png</string>
<key>BrandingCompanyLogoDark</key>
<string>file:///Library/Application%20Support/Acme/logo-dark.png</string>
```

The example below uses a dark wordmark for light windows and a light one for dark windows.

**Light appearance**

**Dark appearance**

### Precedence

Only one piece of branding is ever displayed.
The keys are evaluated in this order:

| Order | Key                       | Used when                                     |
| ----- | ------------------------- | --------------------------------------------- |
| 1     | `BrandingCompanyLogoDark` | The window is in dark mode and the key is set |
| 2     | `BrandingCompanyLogo`     | The key is set                                |
| 3     | `BrandingCompanyName`     | Neither logo key applies                      |

A logo URL that uses any other scheme is ignored, as if the key was not set at all.
If a logo URL is accepted but the image cannot be loaded - for example the file is missing, or is not an image format that macOS can read - Santa falls back to `BrandingCompanyName`.
Set that key alongside the logo keys so that there is always something to display.

### Terminal messages

Blocks that happen in a terminal are also branded, but only ever with `BrandingCompanyName`, as logos cannot be drawn on a TTY:

```text
Santa

The following application has been blocked from executing
because its trustworthiness cannot be determined

Reason:      No matching rule
Path:        /Applications/Malware.app/Contents/MacOS/Malware
Identifier:  60055b1f6fb276bfacf61f91505a72201987f20ad8b6867cce3058f4c0f0f5e5
Parent:      bash (2511)

Managed by: Acme Corporation
```

### Custom messages

Branding covers who manages the machine.
To change what the dialogs _say_, see the `UnknownBlockMessage`, `BannedBlockMessage`, `FileAccessBlockMessage`, `BannedUSBBlockMessage`, `EventDetailURL`, and `EventDetailText` keys on the Configuration: Keys page.
Rules synced from a server can also carry their own message and URL, which override the configured defaults.

# Santa: File-Access Authorization

File Access Authorization (FAA) policies are defined using a plist configuration
file. The policy can be specified either in a
separate file or
in-line with the rest of the Santa
configuration.

If the policy is specified in a separate file, Santa will periodically re-read
this file. By default this will occur every 10 minutes but the interval can be
overridden.

### Policy Structure

The policy file has a hierarchical structure with root-level configuration and
individual watch rules.

#### Root Level Keys

- `Version` (required): Policy version identifier that will be reported in events
- `EventDetailURL` (optional): URL displayed when users receive block notifications. Supports variable substitution (e.g., `%hostname%`, `%rule_name%`, `%file_identifier%`)
- `EventDetailText` (optional): Button label text for the notification dialog, maximum 48 characters. Defaults to 'Open'.
- `WatchItems` (optional): Dictionary containing the individual monitoring rules

:::tip

If you want a default URL and button text for all file access events without
configuring them in every FAA policy, you can set the global
FileAccessEventDetailURL and
FileAccessEventDetailText
configuration keys. Per-policy `EventDetailURL` and `EventDetailText` values
(and per-rule overrides) will take precedence over these global defaults.

:::

#### Watch Item Structure

Each entry in the `WatchItems` dictionary represents a single rule. The key for
each entry is the rule name, which will be used in logs and in the block
notification UI.

:::info

Rule names (the `WatchItems` dictionary keys) must be 1-64 characters long and
match the regular expression `^[A-Za-z0-9._:-]+$`, containing only letters,
digits, periods, colons, hyphens, and underscores. For example, `ChromeCookies`,
`my_rule_1`, and `my-rule.v2` are valid, but `My Rule` and `rule=1` are not.
Invalid names will be rejected and an error will be logged.

:::

Each rule contains three main components:

- `Paths`: Array of path patterns to monitor
- `Processes`: List of allowed/denied processes with specific identifiers
- `Options`: Settings for rule behavior

### Basic Example

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>Version</key>
	<string>v0.1</string>
	<key>EventDetailURL</key>
	<string>https://my-server/faa/%hostname%/%rule_name%/%file_identifier%</string>
	<key>WatchItems</key>
	<dict>
		<key>UserFoo</key>
		<dict>
			<key>Paths</key>
			<array>
				<dict>
					<key>Path</key>
					<string>/Users/*/tmp/foo</string>
					<key>IsPrefix</key>
					<true/>
				</dict>
			</array>
			<key>Options</key>
			<dict>
				<key>AllowReadAccess</key>
				<false/>
				<key>AuditOnly</key>
				<true/>
				<key>RuleType</key>
				<string>PathsWithAllowedProcesses</string>
				<key>ParentDirectoryProtection</key>
				<string>enforce</string>
			</dict>
			<key>Processes</key>
			<array>
				<dict>
					<key>TeamID</key>
					<string>EQHXZ8M8AV</string>
					<key>SigningID</key>
					<string>com.google.Chrome.helper</string>
				</dict>
			</array>
		</dict>
	</dict>
</dict>
</plist>
```

### Path Configuration

Paths can be specified using exact matches or wildcard patterns:

- Exact paths: `/etc/sudoers`
- Wildcards: `/Users/*/Documents/*`

Each path entry can include:

- `Path` (required): The path pattern to monitor
- `IsPrefix` (optional): Boolean indicating whether the path represents prefix matching. When `true`, the rule will match files nested inside directories. When `false` or omitted, wildcards only match files/directories at that level without recursing.

:::important

If a configuration contains multiple rules with overlapping configured paths,
only one rule will be applied. Which rule will be applied is undefined, so take
care not to define rules with duplicate paths.

:::

#### Path Globs

Path globs represent a point-in-time snapshot. Globs are expanded when a
configuration is applied and periodically re-evaluated based on the
FileAccessPolicyUpdateIntervalSec
setting.

When multiple path globs or prefixes match an operation, the rule with the "most
specific" or longest match is applied.

Glob pattern support is provided by the libc
[`glob(3)`](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man3/glob.3.html)
function. Extended glob patterns, such as globstar (`**`), are not supported.

#### Path Resolution

All configured paths are case-sensitive and must match the case as stored on the
filesystem.

Due to system limitations, Santa cannot reliably monitor hard-linked resources.
To help mitigate bypasses, Santa will not allow the creation of hard links for
monitored paths. If hard links previously existed for monitored paths, Santa
cannot guarantee that access via these other links will be monitored.

Configured path globs must refer to resolved paths only. Monitoring access on
symbolic links is not supported. This is important as some common macOS paths
are symbolic links (e.g., `/tmp` and `/var` are both symlinks into `/private`).

### Process Matching

Processes can be matched using several identifiers:

- **Signing ID**: Specified with the `SigningID` key (e.g., `EQHXZ8M8AV:com.google.Chrome.helper`)
- **Team ID**: Specified with the `TeamID` key (e.g., `ZMCG7MLDV9`)
- **Platform Binary**: Specified with the `PlatformBinary` boolean key
- **CDHash**: Specified with the `CDHash` key (e.g., `397d55ebec87943ea3c3fe6b4d4f47edc490d25e`)
- **Leaf Certificate Hash**: Specified with the `CertificateSha256` key
- **Binary Path**: Specified with the `BinaryPath` key (e.g., `/Applications/Safari.app/Contents/MacOS/Safari`)

:::tip

Signing IDs must be scoped to a specific TeamID. You can use the same format as
binary authorization rules where the SigningID is prefixed with the TeamID (e.g.
`TeamID:SigningID`). For platform binaries, you can use the hard coded string
`platform` as the TeamID (e.g. `platform:com.apple.yes`).

:::

#### Signing ID Wildcards

A `SigningID` value can contain a `*` wildcard that matches zero or more
characters. This is useful when a vendor ships many related binaries. For
example, `platform:com.apple.XProtectFramework.plugins.*` matches every XProtect
remediator, including ones added by future XProtect updates.

The wildcard can appear anywhere in the value:

| SigningID                               | Matches                                                                                   | Does not match                         |
| --------------------------------------- | ----------------------------------------------------------------------------------------- | -------------------------------------- |
| `com.apple.XProtect*`                   | `com.apple.XProtectFramework.XProtect`, `com.apple.XProtectFramework.plugins.Eicar`       | `com.apple.xprotectd`                  |
| `com.apple.XProtectFramework.plugins.*` | `com.apple.XProtectFramework.plugins.Eicar`, `com.apple.XProtectFramework.plugins.Adload` | `com.apple.XProtectFramework.XProtect` |
| `*-aws`                                 | `cli-aws`, `com.example.sync-aws`, `-aws`                                                 | `cli-aws-helper`, `cli-AWS`            |
| `com.example.*.daemon`                  | `com.example.sync.daemon`                                                                 | `com.example.daemon`                   |

The following rules apply:

- A wildcard Signing ID must be scoped with a Team ID or `PlatformBinary`. Use
  the `TeamID` or `PlatformBinary` key, or the `TeamID:` / `platform:` prefix
  (e.g. `platform:com.apple.XProtect*`). Without one, the policy is rejected.
- Only the first `*` is a wildcard. Any later `*` is matched literally, so a
  value like `com.*.*.daemon` will almost never match anything.
- Matching is case-sensitive.

:::warning

Specifying binaries by full path using `BinaryPath` is not very secure, as
binaries can easily be moved. This should only be used as a last resort.
Additionally, the `BinaryPath` key does not support glob patterns (`*`).

:::

### Rule Options

The `Options` dictionary within each rule supports the following keys:

- `RuleType` (required): Defines whether the rule is data-centric or process-centric:
  - `PathsWithAllowedProcesses`: Data-centric, only listed processes can access the paths
  - `PathsWithDeniedProcesses`: Data-centric, listed processes cannot access the paths
  - `ProcessesWithAllowedPaths`: Process-centric, listed processes can only access specified paths
  - `ProcessesWithDeniedPaths`: Process-centric, listed processes cannot access specified paths

- `AllowReadAccess` (optional): Boolean controlling whether read access is allowed. When `false`, both read and write access are monitored/blocked. When `true`, only write access is monitored/blocked. Defaults to `true` if not specified.

- `AuditOnly` (optional): Boolean. When `true`, violations are logged but not blocked. Defaults to `true`.

- `ParentDirectoryProtection` (optional): String. How the rule treats renaming or cloning a directory that contains one of its paths: `audit`, `enforce`, or `disabled`. Defaults to `audit`, which logs violations but does not block them. See Parent Directories. Requires Santa 2026.9+.

- `EventDetailURL` (optional): Rule-specific URL that overrides the top-level EventDetailURL.

- `EventDetailText` (optional): Custom button label text for this specific rule, overriding the root-level setting.

- `BlockMessage` (optional): Custom message to be shown in the dialog presented to users upon a violation. Defaults to a reasonable, generic message that the action was blocked.

- `EnableSilentMode` (optional): Boolean. When `true`, violations are logged but no notification is shown to the user. Defaults to `false`.

- `EnableSilentTTYMode` (optional): Boolean. When `true`, violations are logged, but no notification is sent to the controlling TTY. Defaults to `false`.

### Rule Type Selection

Choose your rule type based on what you're protecting:

| Goal                                                  | Rule Type                                                 |
| ----------------------------------------------------- | --------------------------------------------------------- |
| Protect specific files/paths from unauthorized access | `PathsWithAllowedProcesses` or `PathsWithDeniedProcesses` |
| Restrict what a specific process can access           | `ProcessesWithAllowedPaths` or `ProcessesWithDeniedPaths` |

**Data-centric example**: Protect browser cookies from theft by limiting access to the cookie files to only the browser processes.

**Process-centric example**: Prevent AirDrop processes from reading files in folders containing sensitive corporate data.

### EventDetailURL placeholders

When an FAA rule blocks access to a file, the user will be presented with a block notification dialog. On this dialog a
button can be displayed which will take the user to a page with more information about that event. For the button to
appear you must populate the `EventDetailURL` field, either at the top-level of the configuration or in an individual
rule. This URL can contain placeholders, which will be populated at runtime. A placeholder with no value is replaced
with an empty string. The supported placeholders are:

| Placeholder         | Description                                                                                                               |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| `%rule_version%`    | Version of the rule that was violated                                                                                     |
| `%rule_name%`       | Name of the rule that was violated                                                                                        |
| `%file_identifier%` | SHA-256 of the binary that was being executed                                                                             |
| `%accessed_path%`   | The path that was being accessed                                                                                          |
| `%username%`        | The executing user                                                                                                        |
| `%team_id%`         | The team ID that signed this binary, if any |
| `%signing_id%`      | The signing ID of this binary, if any |
| `%cdhash%`          | The binary's CDHash, if any |
| `%machine_id%`      | The ID of the machine, usually the hardware UUID unless [overridden](https://northpole.dev/configuration/keys/#MachineID) |
| `%serial%`          | The serial number of the machine                                                                                          |
| `%uuid%`            | The hardware UUID of the machine                                                                                          |
| `%hostname%`        | The system's full hostname                                                                                                |

### More Information

For complete example policies and use-cases, see the File-Access Authorization
feature documentation and the FAA cookbook.

# Santa: File-Access Authorization

This page lists well-known and/or community-contributed file-access
authorization policy fragments.

### Chrome Browser Cookies

This policy will prevent reads of cookies from Google Chrome, from any profile
managed by any user, except to Chrome itself and the Spotlight indexing
process.

```xml
<key>ChromeCookies</key>
<dict>
		<key>Paths</key>
		<array>
			<dict>
				<key>Path</key>
				<string>/Users/*/Library/Application Support/Google/Chrome/*/Cookies</string>
				<key>IsPrefix</key>
				<true/>
			</dict>
		</array>
		<key>Options</key>
		<dict>
				<key>AllowReadAccess</key>
				<false/>
				<key>AuditOnly</key>
				<false/>
				<key>RuleType</key>
				<string>PathsWithAllowedProcesses</string>
		</dict>
		<key>Processes</key>
		<array>
				<dict>
					<key>SigningID</key>
					<string>com.google.Chrome*</string>
					<key>TeamID</key>
					<string>EQHXZ8M8AV</string>
				</dict>
				<dict>
					<key>SigningID</key>
					<string>com.apple.mdworker_shared</string>
					<key>PlatformBinary</key>
					<true/>
				</dict>

				<dict>
					<key>SigningID</key>
					<string>com.apple.mds</string>
					<key>PlatformBinary</key>
					<true/>
				</dict>

		</array>
</dict>
```

### Chrome Extensions Directory

This policy will prevent reads and writes of extensions used by Google Chrome, in any profile
managed by any user, excepting Chrome itself and the Spotlight indexing
process.

```xml
<key>ChromeExtensions</key>
<dict>
	<key>Paths</key>
	<array>
		<dict>
			<key>Path</key>
			<string>/Users/*/Library/Application Support/Google/Chrome/*/Extensions/</string>
			<key>IsPrefix</key>
			<true/>
		</dict>
	</array>
	<key>Options</key>
	<dict>
		<key>AuditOnly</key>
		<false/>

		<key>AllowReadAccess</key>
		<true/>
		<key>RuleType</key>
		<string>PathsWithAllowedProcesses</string>
	</dict>
	<key>Processes</key>
	<array>
		<dict>
			<key>SigningID</key>
			<string>com.google.Chrome*</string>
			<key>TeamID</key>
			<string>EQHXZ8M8AV</string>
		</dict>
		<dict>
			<key>SigningID</key>
			<string>com.apple.mdworker_shared</string>
			<key>PlatformBinary</key>
			<true/>
		</dict>
		<dict>
			<key>SigningID</key>
			<string>com.apple.mds</string>
			<key>PlatformBinary</key>
			<true/>
		</dict>
		<dict>
			<key>SigningID</key>
			<string>com.apple.mdsync</string>
			<key>PlatformBinary</key>
			<true/>
		</dict>
		<dict>
			<key>SigningID</key>
			<string>com.apple.XProtectFramework.plugins.*</string>
			<key>PlatformBinary</key>
			<true/>
		</dict>
	</array>
</dict>
```

### Slack Cookies

This policy will prevent reads of cookies from the Slack app, except to Slack
itself and the Spotlight indexing process. This is almost identical to the
Chrome Browser rule above because Slack is built with Electron.

The utility of this was highlighted by SpecterOps in their talk
[Modern macOS Read Teaming Tactics](https://www.youtube.com/watch?v=t_L2bdbXkp0&t=2863s)

```xml
<key>SlackCookies</key>
<dict>
		<key>Paths</key>
		<array>
			<dict>
				<key>Path</key>
				<string>/Users/*/Library/Application Support/Slack/Cookies</string>
				<key>IsPrefix</key>
				<true/>
			</dict>
			<dict>
				<key>Path</key>
				<string>/Users/*/Library/Application Support/Slack/StaleCookies</string>
				<key>IsPrefix</key>
				<true/>
			</dict>
			<dict>
				<key>Path</key>
				<string>/Users/*/Library/Containers/com.tinyspeck.slackmacgap/Data/Library/Application Support/Slack/Cookies</string>
				<key>IsPrefix</key>
				<true/>
			</dict>
			<dict>
				<key>Path</key>
				<string>/Users/*/Library/Containers/com.tinyspeck.slackmacgap/Data/Library/Application Support/Slack/StaleCookies</string>
				<key>IsPrefix</key>
				<true/>
			</dict>
		</array>
		<key>Options</key>
		<dict>
				<key>AllowReadAccess</key>
				<false/>
				<key>AuditOnly</key>
				<false/>
				<key>RuleType</key>
				<string>PathsWithAllowedProcesses</string>
		</dict>
		<key>Processes</key>
		<array>
				<dict>
					<key>SigningID</key>
					<string>com.tinyspeck.slackmacgap*</string>
					<key>TeamID</key>
					<string>BQR82RBBHL</string>
				</dict>
				<dict>
					<key>SigningID</key>
					<string>com.apple.mdworker_shared</string>
					<key>PlatformBinary</key>
					<true/>
				</dict>
		</array>
</dict>
```

### Sudoers

This policy prevents the sudoers config file from being modified by any process
except sudo itself. With this installed, users will have to use
`sudo -e /etc/sudoers` to modify the policy.

```xml
<key>Sudoers</key>
<dict>
		<key>Paths</key>
		<array>
			<dict>
				<key>Path</key>
				<string>/private/etc/sudoers</string>
			</dict>
			<dict>
				<key>Path</key>
				<string>/private/etc/sudoers.d/*</string>
				<key>IsPrefix</key>
				<true/>
			</dict>
			<dict>
				<key>Path</key>
				<string>/private/var/db/sudo/ts/*</string>
				<key>IsPrefix</key>
				<true/>
			</dict>
		</array>
		<key>Options</key>
		<dict>
				<key>AllowReadAccess</key>
				<false/>
				<key>AuditOnly</key>
				<false/>
				<key>RuleType</key>
				<string>PathsWithAllowedProcesses</string>
		</dict>
		<key>Processes</key>
		<array>
				<dict>
					<key>SigningID</key>
					<string>com.apple.sudo</string>
					<key>PlatformBinary</key>
					<true/>
				</dict>
		</array>
</dict>
```

### Lockdown Spotlight Importers

Spotlight importers have been used as [a persistence trick for a
while](https://theevilbit.github.io/beyond/beyond_0011/), going back to Patrick Wardle's [talks in 2015](https://www.blackhat.com/docs/us-15/materials/us-15-Wardle-Writing-Bad-A-Malware-For-OS-X.pdf). This was recently used in the
[Sploitlight exploit](https://www.microsoft.com/en-us/security/blog/2025/07/28/sploitlight-analyzing-a-spotlight-based-macos-tcc-vulnerability/).

```xml

<key>SpotlightImporterProtection</key>
<dict>
	<key>Paths</key>
	<array>
		<dict>
			<key>Path</key>
			<string>/Users/*/Library/Spotlight</string>
			<key>IsPrefix</key>
			<true/>
		</dict>
		<dict>
			<key>Path</key>
			<string>/Library/Spotlight</string>
			<key>IsPrefix</key>
			<true/>
		</dict>
	</array>
	<key>Options</key>
	<dict>
		<key>AllowReadAccess</key>
		<true/>
		<key>AuditOnly</key>
		<false/>
		<key>EnableSilentMode</key>
		<true/>
		<key>RuleType</key>
		<string>PathsWithAllowedProcesses</string>
	</dict>
	<key>Processes</key>
	<array>
		<dict>
			<key>SigningID</key>
			<string>com.apple.mds</string>
			<key>PlatformBinary</key>
			<true/>
		</dict>
		<dict>
			<key>SigningID</key>
			<string>com.apple.mdworker</string>
			<key>PlatformBinary</key>
			<true/>
		</dict>
		<dict>
			<key>SigningID</key>
			<string>com.apple.mdworker_shared</string>
			<key>PlatformBinary</key>
			<true/>
		</dict>
		<dict>
			<key>SigningID</key>
			<string>com.apple.mdimport</string>
			<key>PlatformBinary</key>
			<true/>
		</dict>

		<dict>
			<key>SigningID</key>
			<string>com.apple.installer</string>
			<key>PlatformBinary</key>
			<true/>
		</dict>
	</array>
</dict>
```

### Lockdown Docker Desktop Settings

As seen in the [BYOB: Bring your own Blackbox - Containerized Defense Evasion
on macOS](https://www.youtube.com/watch?v=AMbxs2Nh-Rc&t=1s) talk by [Colson
Wilhoit](https://x.com/defsecsentinel) at OBTSv8 you can abuse the Docker
Desktop settings files to get a container running that will evade tools built on
the Endpoint Security Framework. Like Colson said in the talk you can use
Santa's FAA to block access to the Docker settings files, which prevents some
of the attacks.

```xml

<key>DockerSettings</key>
<dict>
  <key>Paths</key>
  <array>
    <dict>
      <key>Path</key>
      <string>/Users/*/Library/Group Containers/group.com.docker/</string>
      <key>IsPrefix</key>
      <true/>
    </dict>
  </array>
  <key>Options</key>
  <dict>
    <key>AllowReadAccess</key>
    <true/>

    <key>AuditOnly</key>
    <false/>
    <key>RuleType</key>
    <string>PathsWithAllowedProcesses</string>
    <key>BlockMessage</key>
    <string>Only Docker Desktop can modify these settings.</string>
  </dict>
  <key>Processes</key>
  <array>
    <dict>
      <key>TeamID</key>
      <string>9BNSXJN65R</string>
    </dict>
  </array>
</dict>
```

# Santa: Transitive Allowlisting

This page lists well-known and/or community-contributed Transitive Allowlisting
rules for various compiler toolchains.

For each toolchain it's important to note that the last binary that writes to
the new binary is the one that should have a rule.

To find that binary, run `eslogger` while you build, and filter for the name
of the output file:

```sh
sudo eslogger close rename clone | grep -F 'OUTPUT_FILE_NAME'
```

A `rename` or `clone` event names the process that renamed or cloned the file.
A `close` event names the process that closed the file. That process changed the
file only if the event has `"modified": true`.

### Xcode

To cover Xcode you will either need `ld`, `lipo`, or `codesign`, depending on
how the project is configured:

* `platform:com.apple.ld`
* `platform:com.apple.lipo`
* `platform:com.apple.security.codesign`

One important caveat: adding an `ALLOWLIST_COMPILER` rule for the codesign
utility could potentially allow any binary to be re-signed and executed.

# Santa: Getting Started

Due to the security features built-in to macOS, deployment of Santa requires
several pre-requisite steps. It is possible to skip these steps but doing so
will require manual intervention to get Santa running and cause pop-ups that
might be confusing to your users.

It is recommended to go through all of the pages in this section
in order.

:::info

If you just want to get Santa running on a single machine for experimentation,
you can skip to the Install Santa Package page.

:::

# Santa: Install Santa Package

With all of the profiles configured you are finally ready to install the Santa
package. We assume that your organization has some mechanism for deploying
packages already, whether that's with an MDM or a packaging tool like Munki.

### Releases

The latest release of Santa is always available
[on GitHub](https://github.com/northpolesec/santa/releases/latest).

Every release includes detailed notes about what has been added and changed and
includes 3 asset files:

- A DMG file, which contains the PKG file. This file is largely unnecessary
  nowadays but is still released for historical reasons.

- A PKG file, which installs Santa and immediately loads it. If an existing
  Santa install is running, the package will seamlessly upgrade.

- A `.tar.gz` file containing the signed `Santa.app` bundle that is installed
  by the PKG file, many configuration files and scripts involved in configuring
  and signing, and a folder containing all of the debug symbols for that
  release.

### Deployment

#### MDM

If you already used an MDM to install the configuration profiles, you can also
use the MDM to install the package. The exact steps to configure this will
differ depending on which MDM you are using, but all should support this
ability.

When configuring this your MDM may support different kinds of applications to
be installed, Santa should be configured as an "Installer Package (.pkg)".
The packages that we distribute are signed and notarized, and in a format
suitable for direct MDM deployment.

The package contains preinstall and postinstall scripts to handle ensure Santa
is fully loaded once the package install is complete, so you should not need to
add extra scripts if this is sorted.

If your MDM supports it, an "Audit and Enforce" mode is ideal as this will
ensure that the Santa package is installed and not removed.

#### Munki

Munki is a very popular open-source software management tool for macOS. Munki
is a client that runs on each macOS machine and retrieves packages from a server
managed by the company.

Munki natively supports macOS installer packages and can enforce that the
package is installed and re-install if the user attempts to remove it. It is
recommended to install Santa as one of the `managed_installs` in your
manifest.

Here's an example PkgInfo that can be imported into a catalog:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>name</key>
    <string>Santa</string>
    <key>version</key>
    <string>2025.3</string>
    <key>description</key>
    <string>Santa, the friendly security tool for macOS</string>
    <key>installs</key>
    <array>
        <dict>
            <key>type</key>
            <string>application</string>
            <key>path</key>
            <string>/Applications/Santa.app</string>
            <key>CFBundleIdentifier</key>
            <string>com.northpolesec.santa</string>
            <key>CFBundleName</key>
            <string>Santa</string>
            <key>CFBundleShortVersionString</key>
            <string>2025.3</string>
        </dict>
    </array>
    <key>blocking_applications</key>
    <array>

    </array>
    <key>receipts</key>
    <array>
        <dict>
            <key>packageid</key>
            <string>com.northpolesec.santa</string>
            <key>version</key>
            <string>2025.3</string>
        </dict>
    </array>
    <key>installer_item_hash</key>
    <string>06a33253a015be318503523df054771786a2d71d99f5e679329f32968d808cc1</string>
    <key>installer_item_location</key>
    <string> ~ you must populate this with the path to santa-2025.3.pkg ~ </string>
    <key>uninstallable</key>
    <false/>
    <key>unattended_install</key>
    <true/>
</dict>
</plist>
```

#### Manual Install

If you're installing Santa on a small number of machines and/or don't have an
MDM, you can manually install the Santa package. This can be done either by
double-clicking the package file in Finder, or using the command-line:

```shell
sudo installer -pkg santa-2025.3.pkg -tgt /
```

#### Homebrew

If you're installing Santa on a small number of machines and/or don't have an
MDM, you can install Santa from homebrew:

```shell
brew install santa
```

You will likely be prompted for your sudo password during installation, this is
expected; Santa cannot be installed in a user folder like normal homebrew
packages.

:::info

The Santa homebrew cask is **not** maintained by the Santa team.

Homebrew has automation that updates the cask version within a few hours of a
new release being published and the install method just installs the package so
everything _should_ work but we cannot offer support for it.

:::

### Verification

You can check that Santa is installed and running using `santactl`:

```shell title="santactl version"
santad               | 2025.3 (build 97)
santactl             | 2025.3 (build 97)
SantaGUI             | 2025.3 (build 97)
Signed by            | North Pole Security, Inc. (ZMCG7MLDV9)
```

```shell title="santactl status"
>>> Daemon Info
  Mode                                            | Monitor
  Log Type                                        | file
  File Logging                                    | No
  Removable Media Blocking                        | Yes
  Removable Media Remounting Mode                 | rdonly, nosuid, noowners
  On Start Removable Media Options                | None
  Watchdog CPU Events                             | 0  (Peak: 3.31%)
  Watchdog RAM Events                             | 0  (Peak: 15.19MB)
>>> Cache Info
  Root cache count                                | 133
  Non-root cache count                            | 3
>>> Database Info
  Binary Rules                                    | 1
  Certificate Rules                               | 0
  TeamID Rules                                    | 8
  SigningID Rules                                 | 4
  CDHash Rules                                    | 2
  Compiler Rules                                  | 2
  Transitive Rules                                | 0
  Events Pending Upload                           | 117
>>> Static Rules
  Rules                                           | 1
>>> Watch Items
  Enabled                                         | Yes
  Policy Version                                  | v1.1
  Rule Count                                      | 1
  Config Path                                     | /var/db/santa/faa.plist
  Last Policy Update                              | 2025/04/17 12:55:46 -0400
>>> Sync Info
  Sync Server                                     | https://my-sync-server/santa/
  Clean Sync Required                             | No
  Last Successful Full Sync                       | 2025/04/17 12:56:01 -0400
  Last Successful Rule Sync                       | 2025/04/17 12:56:01 -0400
  Push Notifications                              | Connected
  Bundle Scanning                                 | Yes
```

# Santa: Lite Package

Alongside the regular Santa deployment package, we also make available a "lite"
package, which is named `santa-lite-YYYY.X.pkg`. This package has Workshop-only
components removed.

### Why does the Lite package exist?

Santa includes an optional network extension for adding telemetry of network
events. While this extension can only be activated by Workshop customers, its
mere presence on disk concerns some users, despite being inert without being
connected to Workshop.

### What's the downside of the Lite package?

The Lite package is built from the same artifacts as the full package, then
re-signed and re-notarized after removing components. It receives less testing -
we run upgrade testing for each release but do not include the Lite variant, as
it would significantly expand our test matrix.

Should you ever want to activate the removed features, you'll need to do a
migration from Lite to full package.

### Should I use the Lite package?

If you're a Workshop customer: no, this will prevent certain features from
working.

If you're not a Workshop customer: we recommend the full package. The Lite
package only saves a few megabytes, and the removed components are inert without
Workshop.

### Can I upgrade from Lite to full package?

_Yes_, but the Santa system extension will not be replaced unless the version
number is higher. In practice the code for the running extension should be
identical, but this scenario is not one we test. You may also find systems
reporting that they're running the Lite version after being replaced with the
full version until the machines reboot.

### Can I downgrade from the full package to Lite?

_Yes_ with the same caveat as above and another exception: if Santa is connected
to Workshop it will block a downgrade to the Lite package to avoid breaking
functionality.

# Santa: Migration

This guide outlines the migration process from Google Santa to North Pole
Security (NPS) Santa, designed to ensure a smooth transition with minimal
security coverage gaps.

If you are not currently running Google Santa, you should instead read the
Getting Started page.

### Pre-requisites

- Active Google Santa installation
- MDM (Mobile Device Management)
  - If you do not use an MDM jump to installing NPS Santa
- A method to deploy the NPS Santa installer package

### Migration Steps

#### 1. Configure System Extensions

- (Optional) Add a Team ID rule for North Pole Security's Team ID (`ZMCG7MLDV9`)
  to Gogle Santa. This is to gauarantee that complex MDM setups don't allow Google
  Santa to block NPS Santa if they try to start simultaneously.

- Either add it as a Static Rule, use `santactl rule` or via your sync server.

- Update your MDM configuration to allow both Google and NPS Santa system
  extensions simultaneously. This dual-authorization is temporary but necessary
  for a seamless transition.

- Deploy an updated TCC profile for NPS Santa also

- See the prior pages in this section for how to configure profiles.

#### 2. Install NPS Santa

Deploy the [latest NPS Santa
release](https://github.com/northpolesec/santa/releases/latest) to your systems.
The installer is designed with migration support.

- NPS Santa will remain dormant after installation - It will automatically
  monitor for the removal of Google Santa - At this point in time, NPS Santa will
  **not** appear in `systemextensionsctl list` output.

:::warning
To avoid system extension authorization popups, ensure the MDM has
applied the configurations from step #1 before deploying the NPS Santa
installer.
:::

#### 3. Remove Google Santa

Through your MDM:

- Remove Google Santa from the allowed system extensions list - This will
  trigger the automatic unloading of Google Santa - NPS Santa will detect the
  removal and finish loading itself within a few seconds

:::warning
To minimize security coverage downtime, ensure the NPS Santa
installer has run before removing Google Santa from the allowed system
extensions list
:::

If you do not use an MDM:

- Remove Google Santa by dragging `/Applications/Santa.app` to the trash
- Respond affirmitively to the admin authorization popup dialog

#### 4. Verification

NPS Santa should now be installed and running:

```shell
$ systemextensionsctl list
2 extension(s)
--- com.apple.system_extension.endpoint_security
enabled	active	teamID	bundleID (version)	name	[state]
		EQHXZ8M8AV	com.google.santa.daemon (2024.9/2024.9.674285143)	santad	[terminated waiting to uninstall on reboot]
*	*	ZMCG7MLDV9	com.northpolesec.santa.daemon (2024.10/2024.10.49)	santad	[activated enabled]
```

The terminated Google Santa entry will be cleared on the next reboot. In a
terminated state, Google Santa does not affect NPS Santa.

You should also verify that `santactl version` reports the NPS Santa version
that you installed, signed by North Pole Security:

```shell
$ santactl version
santad               | 2025.3 (build 94)
santactl             | 2025.3 (build 94)
SantaGUI             | 2025.3 (build 94)
Signed by            | North Pole Security, Inc. (ZMCG7MLDV9)
```

# Santa: Network Extension

Santa includes an optional network [system
extension](https://developer.apple.com/documentation/systemextensions) that can
monitor and control network traffic. It provides two capabilities: a content
filter for monitoring network flows and a DNS proxy for intercepting DNS queries.

:::info

The network extension requires a [Workshop](https://northpole.security/) subscription
and will not activate without one.

:::

### Installation

#### Enabling the feature

Workshop customers must enable the network extension on a
[tag](https://docs.workshop.cloud/tags). Navigate to the tag's sync
settings and enable the **Network Extension** setting. The network extension
will only be installed on hosts that are members of a tag with this setting
enabled.

#### Automatic installation

The network extension is lazily installed by default. Activating a network
extension tears down all existing network connections, which can disrupt users.
To minimize impact, Santa will automatically install or upgrade the network
extension when:

- The system reboots
- The system wakes from sleep (e.g. when the laptop lid opens)

The network extension profiles must be installed
for automatic installation to succeed silently. If the profiles are not installed
and a user is logged in, macOS will display its standard prompt asking the user
to approve the extension.

#### Manual installation

If you need to install the network extension immediately, you can trigger it
manually:

```text
sudo santactl install --network-extension
```

:::caution

This will tear down existing network connections and can interrupt active
network operations. Use with care.

:::

### Verification

You can check the status of the network extension using `santactl status`. The
output includes a Network Extension section:

```text title="santactl status"
>>> Network Extension
  Enabled                   | Yes
  Loaded                    | Yes
```

- **Enabled** means the appropriate Workshop settings have been configured to
  allow the network extension to run on the system.
- **Loaded** means the network extension has been installed and activated via the
  network extension provider configuration.

You can also run `santactl version` to view version information:

```text title="santactl version"
santad               | 2026.3 (build 187)
santactl             | 2026.3 (build 187)
SantaGUI             | 2026.3 (build 187)
santanetd (BETA)     | 2026.3 (build 187)
Signed by            | North Pole Security, Inc. (ZMCG7MLDV9)
```

If a newer version of the network extension is available, it will be noted in the
output and installed on the next reboot or sleep/wake cycle.

### Removal

1. In Workshop, turn off the **Network Extension** setting on every tag that
   has it. The extension then stops filtering and allows all traffic, but the
   extension and its content filter and DNS proxy configurations stay
   installed. While the setting is on, Santa tries to install the extension
   again on boot and wake, and users can see approval prompts.
2. If your system extension profile lists
   `com.northpolesec.santa.netd` in `NonRemovableSystemExtensions`, remove it
   from that list. macOS rejects the deactivation in the next step until you do.
3. To remove the content filter and DNS proxy configurations and deactivate the
   extension on a host, run:

   ```sh
   sudo /Applications/Santa.app/Contents/MacOS/Santa --unload-network-extension
   ```

4. In your system extension profile, remove `com.northpolesec.santa.netd` from
   the allowed system extensions, and from `NonRemovableFromUISystemExtensions`
   if you listed it there. Keep `com.northpolesec.santa.daemon`, which Santa
   needs to run.

The Web Content Filter and DNS Proxy payloads only pre-approve the extension.
You can remove them after step 1.

# Santa: Profiles: Background Apps

Santa has components that run in the background (e.g. for presenting
notifications to users, for syncing, etc.). Starting in macOS 13 Ventura, users
will receive notifications whenever a piece of software is installed that is
able to run in the background and so installing the Santa package can cause
these "Background Items Added" notifications to appear. These notifications can
be suppressed by installing a profile with your MDM.

### Generating the profile

The process for adding a "Service Management" profile to your machines will
differ depending on which MDM you are using. Many MDMs have specific support for
this kind of profile, usually labelled as a "Login & Background Items" or
"Service Management" profile.

You will need the following information to configure this profile:

- Identifier Type: Team Identifier

- Identifier: `ZMCG7MLDV9`

### Example profile

If your MDM doesn't have an option to add a Service Management profile but does
have the option for deploying custom profiles, you can use the following
example as a template.

```xml showLineNumbers title="santa-background.mobileconfig"
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
    <dict>
        <key>PayloadUUID</key>
        <string>C5F3332F-9DEA-4FE5-924E-81708D962874</string>
        <key>PayloadType</key>
        <string>Configuration</string>
        <key>PayloadOrganization</key>
        <string>My Company</string>
        <key>PayloadIdentifier</key>
        <string>com.mycompany.santa.servicemanagement.C5F3332F-9DEA-4FE5-924E-81708D962874</string>
        <key>PayloadDisplayName</key>
        <string>Santa: Background Apps</string>
        <key>PayloadDescription</key>
        <string>Suppress notifications about Santa background apps</string>
        <key>PayloadScope</key>
        <string>System</string>
        <key>PayloadVersion</key>
        <integer>1</integer>
        <key>PayloadEnabled</key>
        <true />
        <key>PayloadRemovalDisallowed</key>
        <true />
        <key>PayloadContent</key>
        <array>
            <dict>
                <key>PayloadUUID</key>
                <string>1161A7ED-2E7B-4744-B933-D3B9F58A1AAE</string>
                <key>PayloadType</key>
                <string>com.apple.servicemanagement</string>
                <key>PayloadOrganization</key>
                <string>My Company</string>
                <key>PayloadIdentifier</key>
                <string>com.mycompany.santa.servicemanagement.1161A7ED-2E7B-4744-B933-D3B9F58A1AAE</string>
                <key>PayloadDisplayName</key>
                <string>Background Apps</string>
                <key>PayloadDescription</key>
                <string>Allows Santa background tasks without notifications</string>
                <key>PayloadVersion</key>
                <integer>1</integer>
                <key>Rules</key>
                <array>
                    <dict>
                        <key>RuleType</key>
                        <string>TeamIdentifier</string>
                        <key>RuleValue</key>
                        <string>ZMCG7MLDV9</string>
                    </dict>
                </array>
            </dict>
        </array>
    </dict>
</plist>
```

# Santa: Profiles: Santa Configuration

Santa has _many_ configuration options controlling its behavior. The
configuration is expected to be deployed as a macOS [configuration
profile](https://developer.apple.com/business/documentation/Configuration-Profile-Reference.pdf)
by an MDM.

### Generating the profile

As Santa's profile is not part of macOS, there is no built-in support in any
MDM and you will instead need to deploy the configuration as a "Custom Profile".

The full set of configuration options is detailed on the
Configuration: Keys page and you can generate a profile
using the Configuration: Generator page.

Once you have the completed profile, you can upload or paste it into your MDM's
configuration page for deployment. The details of how to do this differ between
MDM vendors so you may need to refer to your MDM documentation for assistance.

### Example profile

Below is an example configuration profile that includes a _subset_ of the keys
available.

```xml showLineNumbers title="santa-configuration.mobileconfig"
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>PayloadContent</key>
	<array>
		<dict>

			<key>ClientMode</key>
			<integer>1</integer>
			<key>EnableSilentMode</key>
			<false/>
			<key>EventDetailText</key>
			<string>Open sync server</string>
			<key>EventDetailURL</key>
			<string>https://sync-server-hostname/blockables/%file_sha%</string>
			<key>FileChangesRegex</key>
			<string>^/(?!(?:private/tmp|Library/(?:Caches|Managed Installs/Logs|(?:Managed )?Preferences))/)</string>
			<key>MachineIDKey</key>
			<string>MachineUUID</string>
			<key>MachineIDPlist</key>
			<string>/Library/Preferences/com.company.machine-mapping.plist</string>
			<key>MachineOwnerKey</key>
			<string>Owner</string>
			<key>MachineOwnerPlist</key>
			<string>/Library/Preferences/com.company.machine-mapping.plist</string>
			<key>ModeNotificationLockdown</key>
			<string>Entering Lockdown mode</string>
			<key>ModeNotificationMonitor</key>
			<string>Entering Monitor mode&lt;br/&gt;Please be careful!</string>
			<key>MoreInfoURL</key>
			<string>https://sync-server-hostname/moreinfo</string>
			<key>StaticRules</key>
			<array>
				<dict>

					<key>identifier</key>
					<string>ZMCG7MLDV9</string>
					<key>policy</key>
					<string>ALLOWLIST</string>
					<key>rule_type</key>
					<string>TEAMID</string>
				</dict>
				<dict>

					<key>identifier</key>
					<string>b7c1e3fd640c5f211c89b02c2c6122f78ce322aa5c56eb0bb54bc422a8f8b670</string>
					<key>policy</key>
					<string>BLOCKLIST</string>
					<key>rule_type</key>
					<string>BINARY</string>
				</dict>
			</array>
			<key>SyncBaseURL</key>
			<string>https://sync-server-hostname/api/santa/</string>

			<key>PayloadDisplayName</key>
			<string>Santa Configuration</string>
			<key>PayloadIdentifier</key>
			<string>com.mycompany.santa.359E3C7D-396F-4C45-99E7-F429620B9B21</string>
			<key>PayloadType</key>
			<string>com.northpolesec.santa</string>
			<key>PayloadVersion</key>
			<integer>1</integer>
		</dict>
	</array>
	<key>PayloadDescription</key>
	<string>Manages Santa's configuration</string>
	<key>PayloadDisplayName</key>
	<string>Santa: Configuration</string>
	<key>PayloadIdentifier</key>
	<string>com.mycompany.santa</string>
	<key>PayloadOrganization</key>
	<string>My Company</string>
	<key>PayloadRemovalDisallowed</key>
	<true/>
	<key>PayloadScope</key>
	<string>System</string>
	<key>PayloadType</key>
	<string>Configuration</string>
	<key>PayloadUUID</key>
	<string>AFA02DE3-ACA6-49C4-9980-A3664E22E446</string>
	<key>PayloadVersion</key>
	<integer>1</integer>
</dict>
</plist>
```

# Santa: Profiles: Network Extension

Santa includes an optional network [system
extension](https://developer.apple.com/documentation/systemextensions) that can
monitor and control network traffic. It provides two capabilities: a content
filter for monitoring network flows and a DNS proxy for intercepting DNS queries.
:::info

The network extension requires a [Workshop](https://northpole.security/) subscription
and will not activate without one.

:::

Like the endpoint security system extension, loading the network extension
requires approval. For organizations deploying Santa, this step can be automated
by sending an appropriate profile via an MDM.

Enabling the network extension requires two separate payloads: a
[Web Content Filter](https://developer.apple.com/documentation/devicemanagement/webcontentfilter)
payload for the content filter provider and a
[DNS Proxy](https://developer.apple.com/documentation/devicemanagement/dnsproxy)
payload for the DNS proxy provider.

:::warning

You must also update your system extension profile
to allow the network extension. Without this, macOS will not permit the extension
to load without manual user intervention.

:::

For installation and verification steps, see the
Network Extension page.

### Generating the profile

The process for adding these payloads to your machines will differ depending on
which MDM you are using. Many MDMs have specific support for these kinds of
profiles. In that case, you will need the following information:

#### Content Filter

- Filter Type: `Plugin`
- Plugin Bundle ID: `com.northpolesec.santa`
- Filter Data Provider Bundle Identifier: `com.northpolesec.santa.netd`
- Filter Data Provider Designated Requirement: `identifier "com.northpolesec.santa.netd" and anchor apple generic and certificate 1[field.1.2.840.113635.100.6.2.6] and certificate leaf[field.1.2.840.113635.100.6.1.13] and certificate leaf[subject.OU] = "ZMCG7MLDV9"`
- Filter Sockets: `true`
- Filter Packets: `false`

#### DNS Proxy

- App Bundle Identifier: `com.northpolesec.santa`
- Provider Bundle Identifier: `com.northpolesec.santa.netd`

### Example Profile

If your MDM doesn't have an option to add Content Filter or DNS Proxy profiles
but does have the option for deploying custom profiles, you can use the following
example as a template.

```xml showLineNumbers title="santa-network-extension.mobileconfig"
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>PayloadContent</key>
	<array>
		<dict>
			<key>PayloadType</key>
			<string>com.apple.webcontent-filter</string>
			<key>PayloadIdentifier</key>
			<string>com.northpolesec.santa.content-filter</string>
			<key>PayloadUUID</key>
			<string>A1B2C3D4-5555-6666-7777-888899990000</string>
			<key>PayloadVersion</key>
			<integer>1</integer>
			<key>PayloadDisplayName</key>
			<string>Santa Content Filter</string>
			<key>UserDefinedName</key>
			<string>Santa Content Filter</string>
			<key>FilterType</key>
			<string>Plugin</string>
			<key>PluginBundleID</key>
			<string>com.northpolesec.santa</string>
			<key>FilterDataProviderBundleIdentifier</key>
			<string>com.northpolesec.santa.netd</string>
			<key>FilterDataProviderDesignatedRequirement</key>
			<string>identifier "com.northpolesec.santa.netd" and anchor apple generic and certificate 1[field.1.2.840.113635.100.6.2.6] and certificate leaf[field.1.2.840.113635.100.6.1.13] and certificate leaf[subject.OU] = "ZMCG7MLDV9"</string>
			<key>FilterSockets</key>
			<true/>
			<key>FilterPackets</key>
			<false/>
		</dict>
		<dict>
			<key>PayloadType</key>
			<string>com.apple.dnsProxy.managed</string>
			<key>PayloadIdentifier</key>
			<string>com.northpolesec.santa.dns-proxy</string>
			<key>PayloadUUID</key>
			<string>A1B2C3D4-1111-2222-3333-444455556666</string>
			<key>PayloadVersion</key>
			<integer>1</integer>
			<key>PayloadDisplayName</key>
			<string>Santa DNS Proxy</string>
			<key>AppBundleIdentifier</key>
			<string>com.northpolesec.santa</string>
			<key>ProviderBundleIdentifier</key>
			<string>com.northpolesec.santa.netd</string>
		</dict>
	</array>
	<key>PayloadDisplayName</key>
	<string>Santa Network Extension</string>
	<key>PayloadIdentifier</key>
	<string>com.northpolesec.santa.netd.profile</string>
	<key>PayloadUUID</key>
	<string>A1B2C3D4-AAAA-BBBB-CCCC-DDDDEEEEFFFF</string>
	<key>PayloadType</key>
	<string>Configuration</string>
	<key>PayloadVersion</key>
	<integer>1</integer>
	<key>PayloadScope</key>
	<string>System</string>
	<key>PayloadDescription</key>
	<string>Enables the Santa network content filter and DNS proxy extensions.</string>
</dict>
</plist>
```

# Santa: Profiles: Notifications

Santa can present native macOS notifications to users when it switches between
modes or when certain sync events happen. As these notifications go through the
native macOS notification system it is possible to manage how they are presented
using a profile.

:::note
These notifications are **not** related to the dialogs presented to users when
an action has been blocked, such as an application being prevented from
executing.
:::

### Generating the profile

The process for adding a "Notifications" profile to your machines will differ
depending on which MDM you are using. Many MDMs have specific support for this
kind of profile, usually labelled as a "Notifications" or "Notifications
Settings" profile.

You will need the following information to configure this profile:

- Bundle Identifier: `com.northpolesec.santa`

- Notifications Enabled: True

- Show In Notification Center: True

- Show In Lock Screen: True

- Alert Type: Temporary

- Badges Enabled: True

- Sounds Enabled: False

- Critical Alert Enabled: True

### Example profile

If your MDM doesn't have an option to add a Notifications profile but does have
the option for deploying custom profiles, you can use the following example as a
template.

```xml showLineNumbers title="santa-notifications.mobileconfig"
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>PayloadContent</key>
	<array>
		<dict>
			<key>NotificationSettings</key>
			<array>
				<dict>
					<key>AlertType</key>
					<integer>1</integer>
					<key>BadgesEnabled</key>
					<true/>
					<key>BundleIdentifier</key>
					<string>com.northpolesec.santa</string>
					<key>CriticalAlertEnabled</key>
					<true/>
					<key>NotificationsEnabled</key>
					<true/>
					<key>ShowInLockScreen</key>
					<true/>
					<key>ShowInNotificationCenter</key>
					<true/>
					<key>SoundsEnabled</key>
					<false/>
				</dict>
			</array>
			<key>PayloadDisplayName</key>
			<string>Notifications Payload</string>
			<key>PayloadIdentifier</key>
			<string>com.northpolesec.santa.notificationsettings.F1817DA0-0044-43DD-9540-36EBC60FDA8F</string>
			<key>PayloadOrganization</key>
			<string></string>
			<key>PayloadType</key>
			<string>com.apple.notificationsettings</string>
			<key>PayloadUUID</key>
			<string>510236AE-D7F8-4131-A4CA-5CC930C51866</string>
			<key>PayloadVersion</key>
			<integer>1</integer>
		</dict>
	</array>
	<key>PayloadDescription</key>
	<string>Configures your Mac to automatically enable Notifications settings for Santa</string>
	<key>PayloadDisplayName</key>
	<string>Santa: Notifications settings</string>
	<key>PayloadEnabled</key>
	<true/>
	<key>PayloadIdentifier</key>
	<string>com.mycompany.santa.notificationsettings.069CA123-6129-46A5-8FD1-49322E5A5755</string>
	<key>PayloadOrganization</key>
	<string></string>
	<key>PayloadRemovalDisallowed</key>
	<true/>
	<key>PayloadScope</key>
	<string>System</string>
	<key>PayloadType</key>
	<string>Configuration</string>
	<key>PayloadUUID</key>
	<string>069CA123-6129-46A5-8FD1-49322E5A5755</string>
	<key>PayloadVersion</key>
	<integer>1</integer>
</dict>
</plist>
```

# Santa: Profiles: System Extension

One of the primary components of Santa is a [system
extension](https://developer.apple.com/documentation/systemextensions) that
receives callbacks from macOS when certain events occur and when appropriate
block those events from proceeding. Due to the high level of privilege this
grants, it is necessary to approve the loading of system extensions.

On a single user machine, allowing a system extension to load requires a trip to
the "Login Items & Extensions" pane in System Settings. However, for
organizations deploying Santa to all of their machines, this step can be skipped
by first sending an appropriate profile to the machine via an MDM.

### Generating the profile

The process for adding a System Extension profile to your machines will differ
depending on which MDM you are using. Many MDMs have specific support for this
kind of profile. In that case, you will need the following information:

- Team Identifier: `ZMCG7MLDV9`

* Allowed extension types: "Endpoint Security Extensions" or `EndpointSecurityExtension`.

- Allowed extensions: `com.northpolesec.santa.daemon`

:::tip
If your MDM requires you to pick between "Allow system extension types" or
"Allow specific system extensions", it is better to choose "Allow specific
system extensions".
:::

Your MDM _may_ also have options to prevent removal of the system extension,
either by itself or by a user (`NonRemovableSystemExtensions` or
`NonRemovableFromUISystemExtensions` keys). If these are available you should
strongly consider enabling them; they make it much more difficult for both users
and malicious scripts from bypassing Santa. If you decide at some later point to
uninstall Santa, you will need to remove the system extension profile before
attempting to uninstall.

:::info Network Extension
Enterprise deployments that include Santa's network
extension should also allow the following in this
profile:

- Allowed extension types: `NetworkExtension`
- Allowed extensions: `com.northpolesec.santa.netd`

The highlighted lines in the example below include the network extension. These
lines can be safely removed if you are not deploying the network extension.
:::

### Example Profile

If your MDM doesn't have an option to add a System Extension profile but does
have the option for deploying custom profiles, you can use the following
example as a template.

```xml showLineNumbers title="santa-system-extension.mobileconfig"
<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1">
<dict>

	<key>PayloadUUID</key>
	<string>CAA3F5F6-4519-410D-960B-FDC323FA08E2</string>
	<key>PayloadType</key>
	<string>Configuration</string>
	<key>PayloadOrganization</key>
	<string>My Company</string>
	<key>PayloadIdentifier</key>
	<string>com.mycompany.santa.sysx-policy.CAA3F5F6-4519-410D-960B-FDC323FA08E2</string>
	<key>PayloadDisplayName</key>
	<string>Santa: System Extension</string>
	<key>PayloadDescription</key>
	<string>Automatically enable Santa's EndpointSecurityExtension</string>
	<key>PayloadVersion</key>
	<integer>1</integer>
	<key>PayloadEnabled</key>
	<true/>
	<key>PayloadRemovalDisallowed</key>
	<true/>
	<key>PayloadScope</key>
	<string>System</string>
	<key>PayloadContent</key>
	<array>
		<dict>
			<key>PayloadUUID</key>
			<string>67EF74B6-F4FB-49FC-A086-5DE3E61B838A</string>
			<key>PayloadType</key>
			<string>com.apple.system-extension-policy</string>
			<key>PayloadOrganization</key>
			<string>My Company</string>
			<key>PayloadIdentifier</key>
			<string>com.mycompany.santa.sysx-policy.67EF74B6-F4FB-49FC-A086-5DE3E61B838A</string>
			<key>PayloadDisplayName</key>
			<string>Sysx</string>
			<key>PayloadDescription</key>
			<string>Allow Santa's system extension and prevent removal.</string>
			<key>PayloadVersion</key>
			<integer>1</integer>
			<key>PayloadEnabled</key>
			<true/>
			<key>AllowedSystemExtensions</key>
			<dict>
				<key>ZMCG7MLDV9</key>
				<array>
					<string>com.northpolesec.santa.daemon</string>

					<string>com.northpolesec.santa.netd</string>
				</array>
			</dict>
			<key>AllowedSystemExtensionTypes</key>
			<dict>
				<key>ZMCG7MLDV9</key>
				<array>
					<string>EndpointSecurityExtension</string>

					<string>NetworkExtension</string>
				</array>
			</dict>
			<key>NonRemovableSystemExtensions</key>
			<dict>
				<key>ZMCG7MLDV9</key>
				<array>
					<string>com.northpolesec.santa.daemon</string>

					<string>com.northpolesec.santa.netd</string>
				</array>
			</dict>
		</dict>
	</array>
</dict>
</plist>
```

# Santa: Profiles: TCC

macOS requires apps like Santa have "Full Disk Access" permissions in order to
perform authorization decisions and Santa cannot start until until this
permission is granted.  On macOS, this access is controlled by a system called
[Transparency, Consent, and Control
(TCC)](https://support.apple.com/guide/security/controlling-app-access-to-files-secddd1d86a6/web),
which limits access to files and devices to only those applications you have
explicitly approved.

Users can manually grant this permission to applications in System Settings, but
organizations deploying Santa and utilizing an MDM can instead install a
configuration profile that grants this permission.

### Generating the profile

The process for adding a TCC profile to your machines will differ depending on
which MDM you are using. Many MDMs have specific support for this kind of
profile, usually labelled as a "Privacy Configuration Profile" or similar. You
will need the following information to configure this profile:

#### App/Process #1:

- Identifier type: "Bundle ID"
- Identifier: `com.northpolesec.santa.daemon`
- Code Requirement:

  ```
  identifier "com.northpolesec.santa.daemon" and anchor apple generic and certificate 1[field.1.2.840.113635.100.6.2.6] /* exists */ and certificate leaf[field.1.2.840.113635.100.6.1.13] /* exists */ and certificate leaf[subject.OU] = ZMCG7MLDV9
  ```

- Statically validate this requirement: False
- Permission or Service: `SystemPolicyAllFiles` or `Full-disk Access`
- Access: Allow

#### App/Process #2 (Network Extension):

:::info Network Extension
This entry is only required if you are deploying the network
extension. It can be safely omitted otherwise.
:::

- Identifier type: "Bundle ID"
- Identifier: `com.northpolesec.santa.netd`
- Code Requirement:

  ```
  identifier "com.northpolesec.santa.netd" and anchor apple generic and certificate 1[field.1.2.840.113635.100.6.2.6] /* exists */ and certificate leaf[field.1.2.840.113635.100.6.1.13] /* exists */ and certificate leaf[subject.OU] = ZMCG7MLDV9
  ```

- Statically validate this requirement: False
- Permission or Service: `SystemPolicyAllFiles` or `Full-disk Access`
- Access: Allow

#### App/Process #3:

- Identifier type: "Bundle ID"
- Identifier: `com.northpolesec.santa.bundleservice`
- Code Requirement:

  ```
  identifier "com.northpolesec.santa.bundleservice" and anchor apple generic and certificate 1[field.1.2.840.113635.100.6.2.6] /* exists */ and certificate leaf[field.1.2.840.113635.100.6.1.13] /* exists */ and certificate leaf[subject.OU] = ZMCG7MLDV9
  ```

- Statically validate this requirement: False
- Permission or Service: `SystemPolicyAllFiles` or `Full-disk Access`
- Access: Allow

### Example profile

If your MDM doesn't have an option to add a TCC profile but does have the option
for deploying custom profiles, you can use the following example as a template.

```xml showLineNumbers title="santa-tcc.mobileconfig"
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>PayloadUUID</key>
	<string>9622A065-8AA4-4294-BDA3-71AA5C15BD93</string>
	<key>PayloadType</key>
	<string>Configuration</string>
	<key>PayloadOrganization</key>
	<string>My Company</string>
	<key>PayloadIdentifier</key>
	<string>com.mycompany.santa.tcc-policy.9622A065-8AA4-4294-BDA3-71AA5C15BD93</string>
	<key>PayloadDisplayName</key>
	<string>Santa: TCC</string>
	<key>PayloadDescription</key>
	<string>Grant Santa full-disk access</string>
	<key>PayloadVersion</key>
	<integer>1</integer>
	<key>PayloadEnabled</key>
	<true/>
	<key>PayloadRemovalDisallowed</key>
	<true/>
	<key>PayloadScope</key>
	<string>System</string>
	<key>PayloadContent</key>
	<array>
		<dict>
			<key>PayloadUUID</key>
			<string>8339162A-75E7-4E07-91DC-45DC939A4764</string>
			<key>PayloadType</key>
			<string>com.apple.TCC.configuration-profile-policy</string>
			<key>PayloadOrganization</key>
			<string>My Company</string>
			<key>PayloadIdentifier</key>
			<string>com.mycompany.santa.tcc-policy.8339162A-75E7-4E07-91DC-45DC939A4764</string>
			<key>PayloadDisplayName</key>
			<string>TCC</string>
			<key>PayloadDescription</key>
			<string>Allows full-disk access for Santa</string>
			<key>PayloadVersion</key>
			<integer>1</integer>

			<key>Services</key>
			<dict>
				<key>SystemPolicyAllFiles</key>
				<array>
					<dict>
						<key>Allowed</key>
						<true/>
						<key>CodeRequirement</key>
						<string>identifier "com.northpolesec.santa.daemon" and anchor apple generic and certificate 1[field.1.2.840.113635.100.6.2.6] /* exists */ and certificate leaf[field.1.2.840.113635.100.6.1.13] /* exists */ and certificate leaf[subject.OU] = ZMCG7MLDV9</string>
						<key>Comment</key>
						<string></string>
						<key>Identifier</key>
						<string>com.northpolesec.santa.daemon</string>
						<key>IdentifierType</key>
						<string>bundleID</string>
						<key>StaticCode</key>
						<false/>
					</dict>

					<dict>
						<key>Allowed</key>
						<true/>
						<key>CodeRequirement</key>
						<string>identifier "com.northpolesec.santa.netd" and anchor apple generic and certificate 1[field.1.2.840.113635.100.6.2.6] /* exists */ and certificate leaf[field.1.2.840.113635.100.6.1.13] /* exists */ and certificate leaf[subject.OU] = ZMCG7MLDV9</string>
						<key>Comment</key>
						<string>Network extension - remove if not deploying santanetd</string>
						<key>Identifier</key>
						<string>com.northpolesec.santa.netd</string>
						<key>IdentifierType</key>
						<string>bundleID</string>
						<key>StaticCode</key>
						<false/>
					</dict>

					<dict>
						<key>Allowed</key>
						<true/>
						<key>CodeRequirement</key>
						<string>identifier "com.northpolesec.santa.bundleservice" and anchor apple generic and certificate 1[field.1.2.840.113635.100.6.2.6] /* exists */ and certificate leaf[field.1.2.840.113635.100.6.1.13] /* exists */ and certificate leaf[subject.OU] = ZMCG7MLDV9</string>
						<key>Comment</key>
						<string></string>
						<key>Identifier</key>
						<string>com.northpolesec.santa.bundleservice</string>
						<key>IdentifierType</key>
						<string>bundleID</string>
						<key>StaticCode</key>
						<false/>
					</dict>
				</array>
			</dict>
		</dict>
	</array>
</dict>
</plist>
```

# Santa: Troubleshooting

This page outlines common troubleshooting steps for confirming proper Santa
daemon operation and steps to diagnose and correct common issues.

### Confirming Proper Santa Daemon Operation

The best way to start diagnosing the Santa daemon is by running:

```sh
/usr/local/bin/santactl status
```

If the daemon is up and running, you should see normal status output.

However, if you see a message like "`An error occurred communicating with the
Santa daemon...`", then use the following tips to diagnose the issue.

### Run the doctor command

The doctor command checks Santa and its configuration for potential problems.

```sh
sudo santactl doctor
```

### Enabling Full Disk Access

The Santa daemon is required by the system to have "Full Disk Access" enabled
in order to function. On recent macOS versions, you can ensure this is enabled
using System Settings:

1. Open System Settings from the Apple menu
1. In the left pane, click on "Privacy & Security"
1. In the right pane, click on "Full Disk Access"
1. Ensure that `com.northpolesec.santa.daemon` is selected

If "Full Disk Access" wasn't enabled, re-check `santactl status` to see if the
issue is now resolved. Note that it may take up to 15 seconds for the daemon
to become active if no other issues are present.

### Enabling the System Extension

To confirm the Santa system extension is properly loaded, check the
output of the following command:

```sh
/usr/bin/systemextensionsctl list com.apple.system_extension.endpoint_security
```

Confirm that a line item exists for `com.northpolesec.santa.daemon` with the
expected version and the state is `activated enabled`.

If the extension is in the `activated waiting for the user` state, it must
first be approved to run using System Settings:

1. Open System Settings from the Apple menu.
1. In the left pane, click on "General"
1. In the right pane, click on "Login Items & Extensions"
1. Scroll to "Endpoint Security Extensions" and click the info button
1. Ensure that "Santa" is toggled on.

If Santa wasn't enabled, re-check `systemextensionsctl list`. If it's still
not in the `activated enabled` state, try forcing the extension to load:

```sh
/Applications/Santa.app/Contents/MacOS/Santa --load-system-extension
```

After loading, re-check the output of `systemextensionsctl list`. If issues
persist, reinstall Santa.

### Checking Santa Daemon Logs

The Santa daemon emits warning and error messages for encountered issues. If
it fails to start, check the logs for the cause. Daemon logs can be viewed
with the following command:

```sh
/usr/bin/log stream --level debug --predicate 'sender == "com.northpolesec.santa.daemon"'
```

### Enterprise Deployments

Enterprise deployments are typically managed via MDM, so administrators should
follow the guide on the Getting Started page for
information on creating the necessary configuration profiles.

To diagnose a user device, administrators should first confirm that the MDM is
supervising the computer (via DEP or UAMDM) using the following command:

```sh
/usr/bin/profiles status -type enrollment
```

Profile payloads that require a supervision relationship cannot be applied
manually for testing. Therefore, it's crucial to ensure the MDM connection is
working as expected during mass deployments.

Additionally, confirm the system extension and TCC/PPPC profiles are present, as
described in the Getting Started flow.

### Verifying Expected Functionality

After confirming that Santa is running, you can verify that settings are being
applied as expected by running `santactl status`.

Additionally, reviewing Santa's logs and
telemetry is helpful for understanding Santa's
operation. The documentation on binary authorization
explains precedence and decision-making.

### Invalid Code Signatures

If macOS reports that a binary's code signature is invalid, Santa can only
match the binary with a `BINARY` rule. Santa ignores `CDHASH`, `SIGNINGID`,
`CERTIFICATE`, and `TEAMID` rules for that execution. The same is true for
unsigned binaries.

This often happens while a large app updates itself. A helper process starts
while the app bundle on disk is only partly written. On Apple silicon, the
kernel kills an arm64 process with an invalid signature, and a Santa rule cannot
prevent it. The app usually starts the process again a few seconds later, and it
runs.

Santa 2026.8 and later does not show a block dialog or terminal message when it
blocks a process that the kernel will kill for an invalid signature. Santa still
logs the event, and its `explain` field contains
`Kernel will kill the process for code signature invalidity; suppressing block UI`.

### Sync Client Certificates

Santa uses only the first of these keys that is set to choose a client
certificate for sync. If that key finds no certificate, Santa does not try the
next one.

1. The PKCS#12 file in
   `ClientAuthCertificateFile`.
2. A keychain certificate with the Common Name in
   `ClientAuthCertificateCN`.
3. A keychain certificate with the Issuer Common Name in
   `ClientAuthCertificateIssuerCN`.
4. If none of these keys are set, a keychain certificate issued by a CA that
   the sync server names during the TLS handshake.

Matching is case sensitive. If several keychain certificates match, Santa uses
the one with the latest valid-from date. In Santa 2026.9 and later, if Santa
cannot use a certificate's private key, it tries the next certificate that
matches the same setting. Earlier versions use the newest certificate even if
its private key is not usable, and the TLS handshake can fail.

# Santa: Building

Santa uses [Bazel](https://bazel.build) for building, testing, and releasing.
The `main` branch on GitHub is always the source-of-truth.

### Installing Bazelisk

To ensure everyone is building with the correct version of Bazel, we use
[Bazelisk](https://bazel.build/install/bazelisk), which automatically downloads
the appropriate version of Bazel when run.

If you don't already have bazel/bazelisk installed, you can use homebrew:

```shell
brew install bazelisk
```

This will add both `bazelisk` and `bazel` to your `PATH`.

### Cloning

```shell
git clone https://github.com/northpolesec/santa
cd santa
```

By default your checkout will be in the `main` branch, ready to start developing
at head. As all releases are built from tagged commits, you can check out
a specific release if you wish:

```
git checkout 2025.2
```

If you want to see which tags are available, you can run:

```
git tag --sort=createordate
```

### Building

To make using bazel easier we also have a simple Makefile which just invokes
useful bazel commands. To ensure your changes are formatted correctly and build,
you can run `make` in the root of the Santa repo:

```
make
```

### Testing

To run the full suite of Santa tests, you can run `make test`:

```
make test
```

### Installing

While working on Santa, it is useful to have a quick way to reload all Santa
components. For this we have a special BUILD rule to handle this and it is
exposed as the make command `make reload`.

However, because Santa is a system extension with special entitlements it is not
as trivial to load Santa on a machine that is not registered as a machine owned
by North Pole Security. To work around this, it is possible to reload an "adhoc"
build, but only if you disable SIP:

1. Boot into recvoery mode:

   - For Intel Macs, reboot and hold down `Command + R`
   - For Apple Silicon Macs, power off then press and hold the Power button
     until "Loading startup options" appears. Click Options, then Continue. If
     asked, select a volume to recover then click Next.

2. From the Utilities menu click Terminal.

3. Run `csrutil disable` to turn SIP off.

4. Reboot.

Now you can build and run an adhoc build:

```
bazel run //:reload --define=SANTA_BUILD_TYPE=adhoc
```

### IDE Setup

If you want to use an IDE when developing Santa it is much more useful if your
IDE understands the codebase to make suggestions, allow renaming variables and
following definitions. You can have Bazel generate a compiler commands file that
will let `clangd` understand Santa:

1. Run `make compile_commands`. This will generate a `compile_commands.json`
   file in the root of the workspace.

2. [Configure your
   editor](https://github.com/hedronvision/bazel-compile-commands-extractor?tab=readme-ov-file#editor-setup--for-autocomplete-based-on-compile_commandsjson)
   to use the `compile_commands.json` file for autocompletion.

# Santa: Version Support Policies

This document describes North Pole Security's policies on versioning as it
applies to Santa.

### Santa Version

When responding to help requests (in GitHub issues, MacAdmins Slack, etc.) we
will endeavour to support any version that is under 1 year old but we reserve
the right to request updating to the latest version.

### macOS Version

Santa will always support the latest 3 major releases of macOS.

When a new major version of macOS is released we will temporarily support up
to 4 major versions of macOS, for a period of no less than 3 months from the
date of release.

Features that require a new version of macOS may be included in Santa and
disabled on older OS's. Such features will be called out as such.

| OS Version         | Supported | Comment            |
| :----------------- | :-------: | :----------------- |
| macOS 14 (Sonoma)  | ✅        |                    |
| macOS 15 (Sequoia) | ✅        |                    |
| macOS 26 (Tahoe)   | ✅        | Since 2025.7       |

# Santa: Removable Media (e.g. USB/SD device) Blocking

Removable Media blocking allows blocking removable media such as USB Mass Storage/SD Card storage from mounting, or
forcing devices to be remounted as read-only. This is intended to prevent
data exfiltration.

With this feature configured, any time
a storage device is mounted Santa will evaluate the mount properties; if the
device is _removable_, or _ejectable_, _connected by USB_, or is an _SD card_
and is **not** internal or virtual, then the mount will be processed.

If no re-mount options are configured, matching mounts will be rejected.

You can optionally configure re-mount
flags to apply to
new mounts. When Santa evaluates a mount it will check the mount flags against
those configured. If they match the mount will be allowed to proceed. Otherwise,
the mount will be rejected and the device will be re-mounted using the
configured flags. This can be used to force a mount to always be read-only,
disable SUID binaries, disable execs from the mount, disable browsing, etc.

Another option that can be configured is what action should be taken on
start. By default, any devices that
are mounted when Santa starts are ignored, even if they would have been blocked.
You can instead configure Santa to unmount or remount.

# Santa: Sync Servers

Santa can be configured to synchronize with a central server, to control the
rules that Santa applies, the settings that apply to the host, and to upload
details about executions that have been blocked.

Using Santa with a large fleet of machines is greatly simplified with a sync
server involved. With a sync server configured, local rule management with
the `santactl rule` command is disabled.

### Protocol Overview

Santa's sync protocol is a simple HTTP protocol using [protobuf request/response
messages](https://buf.build/northpolesec/protos/docs/main:santa.sync.v1).

By default, Santa will send its request/responses in JSON form as this was
historically all that was supported. The
SyncEnableProtoTransfer
key can be used to enable binary proto transfers, which is faster to parse and
uses less bandwidth to transfer.

### Sync Flow

When syncing is configured, a process called `santasyncservice` runs in the
background and periodically triggers a sync.

A single sync is split into multiple stages, each responsible for something
different and the stages run in order:

```mermaid
flowchart LR
  Preflight --> EventUpload --> RuleDownload --> Postflight

click Preflight "#preflight"
click EventUpload "#event-upload"
click RuleDownload "#rule-download"
click Postflight "#postflight"

```

- `Preflight` and `Postflight` stages are required and occur on every sync.
- `EventUpload` may be skipped if there are no events to upload.
- `RuleDownload` is required.

If any request to the server fails, or the server responds to a request with a
response other than `200 OK` then the client may attempt to repeat the request
up to 5 times. If none of these requests succeeds, or the original response
indicates that a retry is not worth attempting then the client will abandon the
sync and not move on to the next stage. If the failure occurs before the
`Postflight` request, then any settings that were received in the
`Preflight` will be reverted. If the `RuleDownload` stage had succeeded then
no reversion of rules will be done.

#### Preflight

During `Preflight`, Santa sends data about the host (serial number, hostname, OS
version, model, etc.) and its Santa configuration (current rule counts) to the
server.

The server can respond with many configuration settings for the client to apply,
including the client mode, the event batch size, whether to enable transitive
rules, Removable Media (e.g. USB device) blocking configuration, etc.

The full
[request](https://buf.build/northpolesec/protos/docs/main:santa.sync.v1#santa.sync.v1.PreflightRequest)
and
[response](https://buf.build/northpolesec/protos/docs/main:santa.sync.v1#santa.sync.v1.PreflightResponse)
messages are documented at buf.build.

#### Event Upload

During `EventUpload`, Santa sends data about execution events that the server
may need to know about. The primary purpose of `EventUpload` is to upload
information about executions that Santa has blocked so that a server may
possibly take action. Given this purpose, Santa will only upload events for
executions that were blocked or executions that _would_ have been blocked if
Santa is running in `MONITOR` mode.

When there are events to upload, the client will batch events based on the
`batch_size` field set in the Preflight response (or 50, if the server never
sets a batch size). If there are more events to upload than the batch size, then
the client will make multiple requests until it runs out of events to upload. If
the client has no events to upload, no EventUpload request will be made.

:::tip

Santa will only upload an event for executions when it makes an active uncached
decision. As Santa caches allowed executions aggressively, this implies that
events for executions that were allowed will be infrequent.

:::

It is possible to control which events are uploaded with the
EnableAllEventUpload
and
DisableUnknownEventUpload
configuration options.

The full
[request](https://buf.build/northpolesec/protos/docs/main:santa.sync.v1#santa.sync.v1.EventUploadRequest)
and
[response](https://buf.build/northpolesec/protos/docs/main:santa.sync.v1#santa.sync.v1.EventUploadResponse)
messages are documented at buf.build.

#### Rule Download

During `RuleDownload`, Santa downloads rules from the server and stores them in
its local database ready for future execution requests.

Rules are generally expected to be applied progressively, so that the server
doesn't have to send the full set of rules on every sync. Instead, each time a
client initiates a sync, the server should send only the rules that have been
created/updated since the last time the client synced. Rules are applied in
the order they are received, so a rule of a given type and identifier will
update any existing rule.

To facilitate this progressive application, the server can include a `cursor` in
each RuleDownload response. If this string field is not empty, it signals to the
client that further RuleDownload requests are needed and the cursor is included
in the next request. The server can use this cursor to 'paginate' rules. As the
client downloads these batches of rules, it collects them in memory and then
applies them in a single transaction to the database.

:::note

Santa does not attempt to parse or understand the `cursor` field, it only checks
whether the string is empty or not and if not it makes a further request and
includes the cursor in that request. The format of this field is left up to the
sync server implementor, as long as it serializes to a string.

:::

A caveat to the progressive downloads, is that either the client or the server
can request a [_clean_
sync](https://buf.build/northpolesec/protos/docs/main:santa.sync.v1#santa.sync.v1.SyncType).
When the server tells the client during `Preflight` that it is doing a clean
sync, the client will collect all of the rules from each RuleDownload request as
normal and then apply them after deleting any existing rules. This all happens
within a transaction so the client is never left without any rules, unless the
server responds with an empty rule set.

The full
[request](https://buf.build/northpolesec/protos/docs/main:santa.sync.v1#santa.sync.v1.RuleDownloadRequest)
and
[response](https://buf.build/northpolesec/protos/docs/main:santa.sync.v1#santa.sync.v1.RuleDownloadResponse)
messages are documented at buf.build.

#### Postflight

The `Postflight` stage is used by the client to inform the server that it has
successfully finished syncing.

The request indicates how many rules were received and successfully processed.
It is expected that in response to this request the server will record the last
successful sync time for this host.

The full
[request](https://buf.build/northpolesec/protos/docs/main:santa.sync.v1#santa.sync.v1.PostflightRequest)
and
[response](https://buf.build/northpolesec/protos/docs/main:santa.sync.v1#santa.sync.v1.PostflightResponse)
messages are documented at buf.build.

# Santa: Time Based Rules

A time based rule is a CEL rule whose
expression calls `policy_for_range()`. The call returns one policy while a time
window is open and another while it is closed, so a single rule can allow an
application during working hours and block it for the rest of the week.
Wrapping the in-range policy in `kill_on_expiry()` also quits the processes
the rule allowed once the window closes.

:::info Requirements

Time Based Rules require [Workshop](https://northpole.security/) **2026.8** or
later and Santa **2026.8** or later. Workshop sets a minimum Santa version of
2026.8 on every rule that uses `policy_for_range()`, `kill_on_expiry()`,
`now()`, `weekdays()` or `today(tz)`, so hosts running an older Santa will not
receive the rule.

:::

### How It Works

```clike
policy_for_range(weekdays(), "09:00", "17:00", ALLOWLIST, BLOCKLIST)
```

The expression above allows the binary from 09:00 to 17:00, Monday through
Friday, on each host's own clock, and blocks it at any other time. Three
properties of these rules are worth knowing before writing one:

- **The call is the whole expression.** `policy_for_range()` returns a policy,
  so a bare call is a complete rule. There is no separate schedule to manage;
  the window lives in the rule, next to the identifier it applies to.

- **The host decides.** Santa evaluates the window at the moment of each
  execution using the host's clock, so a host that is offline or asleep still
  opens and closes its windows on time.

- **The result is never cached.** Any expression that calls
  `policy_for_range()` is re-evaluated on every execution. See
  Caching.

### Window Forms

`policy_for_range()` has four forms, one per window shape. The policy
arguments are always last.

| Form | Window | Typical use |
| ---- | ------ | ----------- |
| `policy_for_range(days, start, end, policy, out_of_range_policy)` | A weekly `HH:MM` window on each host's own clock | Working hours, on-call hours, the hours a lab machine may be used |
| `policy_for_range(days, start, end, tz, policy, out_of_range_policy)` | The same window, read in the named time zone | One window fleet-wide, such as a maintenance hour in `America/New_York` |
| `policy_for_range(start_timestamp, end_timestamp, policy, out_of_range_policy)` | One fixed span between two instants | A dated exception: a migration week, an audit, a vendor's support window |
| `policy_for_range(duration, kill_on_expiry(policy))` | A span starting at the moment of the execution | Timed access, where each launch is quit some time later |

#### Weekly Window

```clike
policy_for_range([1, 2, 3, 4, 5], "09:00", "17:00", ALLOWLIST, BLOCKLIST)
```

Without a time zone argument, every host reads the window on its own clock.
The day list `[1, 2, 3, 4, 5]` means Monday through Friday; `weekdays()` is
shorthand for the same list.

#### Weekly Window in a Named Time Zone

```clike
policy_for_range([0, 1, 2, 3, 4, 5, 6], "01:00", "05:00", "UTC", ALLOWLIST, BLOCKLIST)
```

With a time zone argument, every host reads the same calendar, so the window
covers the same four hours everywhere. Use this form for anything that has to
line up with a change window, a market close or a batch job.

#### Fixed Span

```clike
policy_for_range(timestamp("2026-09-14T00:00:00Z"), timestamp("2026-09-21T00:00:00Z"), ALLOWLIST, BLOCKLIST)
```

The start and end are absolute instants, so this form takes no day list and no
time zone. A timestamp literal already carries its offset.

#### Duration

```clike
policy_for_range(duration("30m"), kill_on_expiry(ALLOWLIST))
```

The window is `[now, now + duration)`, so it is always open at the moment the
expression runs. That is why this form takes no out-of-range policy, and why
`kill_on_expiry()` is required: the form exists to set an expiry rather than
to gate a decision. The duration must be positive.

### Window Arguments

#### Days

| Value | Meaning |
| ----- | ------- |
| `0` to `6` | Sunday through Saturday, matching CEL's own `getDayOfWeek()` |
| `weekdays()` | Shorthand for `[1, 2, 3, 4, 5]`, Monday through Friday |
| `[]` | A window that never opens. The out-of-range policy applies at every moment |

A day outside `0` to `6` is an error.

#### Times of Day

`start` and `end` are 24-hour `"HH:MM"` strings, exactly five characters.
`"9:00"` is rejected; write `"09:00"`.

- **An end at or before the start crosses midnight.** The day list applies to
  the day the window _starts_, so `policy_for_range([5], "22:00", "06:00", ...)`
  opens Friday at 22:00 and closes Saturday at 06:00.

- **Equal start and end covers the whole day.** `"00:00", "00:00"` on all
  seven days is a window that is always open.

- **The window is half-open.** It includes the start minute and excludes the
  end minute, so back-to-back occurrences never overlap.

#### Time Zones

The `tz` argument of `policy_for_range()` and `today(tz)` accepts three kinds
of value:

| Value | Resolves to |
| ----- | ----------- |
| `"local"` | The host's own time zone. This is also the default when the form takes no `tz` |
| `"America/New_York"` | Any IANA name in the host's time zone database, including `"UTC"` |
| `"+05:30"` | A fixed `[+-]HH:MM` offset from UTC |

Anything else is an error. A window follows the civil clock of its zone, so a
09:00 to 17:00 window is still 09:00 to 17:00 after a daylight saving change.
The rule never needs editing for it.

### Policies

Both policy slots accept any policy a CEL rule can return, including the
cooldown helpers: `require_touchid_with_cooldown_minutes(N)`,
`require_security_key_with_cooldown_minutes(N)`,
`require_presence_with_cooldown_minutes(N)` and their `_only_` variants. The
out-of-range slot does not have to block. These three combinations cover most
needs:

| In range | Out of range | Effect |
| -------- | ------------ | ------ |
| `ALLOWLIST` | `BLOCKLIST` | Available during the window, blocked outside it |
| `ALLOWLIST` | `require_touchid_with_cooldown_minutes(60)` | Available during the window, needs Touch ID outside it |
| `ALLOWLIST` | `AUDIT` | Always available, with out-of-hours executions flagged as audit matches |

`kill_on_expiry()` is narrower. It accepts only policies that let a process
start, because a blocked execution leaves nothing to quit: `ALLOWLIST`,
`AUDIT`, `SEATBELT`, `REQUIRE_TOUCHID`, `REQUIRE_TOUCHID_ONLY`,
`REQUIRE_SECURITY_KEY`, `REQUIRE_SECURITY_KEY_ONLY`, `REQUIRE_PRESENCE`,
`REQUIRE_PRESENCE_ONLY` and any of the cooldown helpers. The wrapped policy
must be written out in the call; a computed policy, such as a ternary inside
`kill_on_expiry()`, is refused.

:::note

A rule that can return `SEATBELT` must carry a seatbelt policy, window or no
window.

:::

### Quitting Processes When the Window Closes

Without `kill_on_expiry()`, a window governs new executions only. A process
that started inside the window keeps running after the window closes, until
the user quits it. Wrapping the in-range policy closes that gap:

```clike
policy_for_range(weekdays(), "09:00", "17:00", kill_on_expiry(ALLOWLIST), BLOCKLIST)
```

#### What Santa Records

Every execution the rule allows while the window is open is recorded against
that rule, along with the deadline the window ends at. Nothing else is
recorded: a process that started before the rule arrived, or that was allowed
by a different rule, is never on the list. This is why time based rules are
never cached. A cached decision would let a process start unrecorded, and so
never be quit.

All the executions recorded under one rule share the **earliest** deadline
recorded for it. A rule has one deadline, not one per launch, and a later
launch never pushes it out. With a weekly or fixed window every execution ends
at the same instant anyway. A countdown is where this shows: launch an app at
10:00 under a 30 minute duration, launch it again at 10:20, and both processes
are quit at 10:30.

Recording requires a rule id assigned by the sync server, so a rule added
locally with `santactl` or through `StaticRules` evaluates its window but never
records a quit.

#### The Warning Notification

Santa warns the user before the deadline. The lead time is 10% of the window's
length, clamped to at least 5 minutes and at most an hour:

| Window | Warning |
| ------ | ------- |
| 8 hours | 48 minutes before the deadline |
| 1 hour | 6 minutes before the deadline |
| 30 minutes | 5 minutes before the deadline |
| Under 5 minutes | At launch |

The notification reads `"<App>" will quit at 5:00 PM.` and lists the
application, its publisher, the user and the window it came from, rendered as
`9:00 AM to 5:00 PM, Mon through Fri` with the time zone appended when the rule
named one. **More Details** adds the path, Signing ID, CDHash and parent
process, and **Copy Details** puts all of it on the clipboard for a support
ticket.

The notification appears once per deadline, and only when a recorded process
is still running.

#### At the Deadline

Santa sends `SIGTERM` to every recorded process, waits 5 seconds, then sends
`SIGKILL` to whatever is still running. Each signal is delivered to the
recorded execution alone; its process group is deliberately not signaled, so a
child it spawned survives unless that child was recorded under the rule in its
own right.

#### What Can Change a Pending Quit

- **A window that is open again defers.** If the rule's window is standing open
  at the deadline, which happens with a 24-hour window or two back-to-back
  occurrences, the deadline moves to the end of the occurrence standing there
  and nothing is quit. A Mac that slept through a deadline wakes into the same
  behavior.

- **Pending quits survive a restart.** They are persisted, so a daemon restart
  or a reboot keeps the deadline. Santa quits anything that came due while it
  was down and re-arms the rest. Processes recorded before a reboot are gone
  with it, but a launch after the reboot under the same rule joins the
  persisted deadline.

- **Editing or deleting the rule cancels its pending quit.** The rule is
  re-checked at the warning and again at the deadline. The next execution under
  the edited rule records a fresh deadline.

- **Moving the clock backwards does not help.** Santa judges every window
  against a clock that only moves forward, so a rolled-back system clock cannot
  reopen a closed window or push out a pending quit.

### Examples

The CEL cookbook has ready-to-use time based rules, each with
a link to try it in the CEL Playground:

- Allow an app only during working hours
- Working hours with Touch ID outside them
- Audit out-of-hours use before enforcing
- One maintenance window for the whole fleet
- Quit an app when the shift ends
- Timed access counted from launch

### Validation

Santa compiles every CEL rule when it is added and rejects one whose expression
does not compile, so the `kill_on_expiry()` misuses below are refused on the
host.

| Expression | Why it is refused |
| ---------- | ----------------- |
| `policy_for_range(duration("30m"), ALLOWLIST)` | The duration form exists to expire access, so it requires `kill_on_expiry()` |
| `kill_on_expiry(ALLOWLIST)` on its own | The wrapper is valid only as the in-range policy of `policy_for_range()` |
| `kill_on_expiry(BLOCKLIST)` | A blocked execution leaves nothing to quit |
| `kill_on_expiry()` in the out-of-range slot | Only the in-range policy can expire |
| `kill_on_expiry("-x" in args ? AUDIT : ALLOWLIST)` | The wrapped policy must be written out, not computed |
| `policy_for_range(...) && euid == 0` | The call returns a policy, not a bool. Use a ternary |
| One `policy_for_range()` inside another's arguments | CEL evaluates every argument, so the inner window would record a quit for executions it never decided. Use a ternary |

Malformed window arguments such as `"9:00"`, `"24:00"`, `[7]` or
`"Mars/Olympus"` compile but fail when evaluated. Santa logs the failure and
skips the rule, or blocks the execution if
`FailClosed` is set.

One rule holds one window. To combine a window with another condition, put the
call in a branch of a ternary:

```clike
"--beta" in args ? policy_for_range(duration("30m"), kill_on_expiry(ALLOWLIST)) : ALLOWLIST
```

### Caching

Santa normally caches a CEL decision per binary. Any expression that calls
`policy_for_range()` is marked non-cacheable and is re-evaluated on every
execution, which is what lets a window turn over and what makes the recording
behind `kill_on_expiry()` complete. `now()` and `today()` have the same effect
for the same reason.

The cost is one CEL evaluation per execution of the binaries the rule covers,
so prefer a narrow identifier over a broad one for frequently executed
binaries.

### Troubleshooting

The daemon logs every step of a pending quit:

```sh
/usr/bin/log stream --level debug --predicate 'sender == "com.northpolesec.santa.daemon"'
```

| Log line | Meaning |
| -------- | ------- |
| `Recorded timed rule kill for <id>: quitting at <t>, warning at <t>` | The first execution under the rule was recorded |
| `Recorded execution under timed rule kill for <id> (pid ...)` | A later execution joined the same deadline |
| `Sending timed rule kill banner for <app> (<id>), quitting at <t>` | The warning notification went to the GUI |
| `Timed rule kill firing for <id>: N recorded process(es)` | The deadline arrived and N processes are being quit |
| `Timed rule kill for <id> deferred: its window is open again until <t>, nothing quit` | The window was standing open at the deadline |
| `Timed rule kill for <id> cancelled: the rule is gone` | The rule was deleted before the deadline |
| `Timed rule kill for <id> cancelled: the rule changed (rule id X -> Y)` | The rule was edited before the deadline |
| `Ignoring timed rule kill for <id>: no server-assigned rule id` | The rule was added locally, so no quit can be recorded |
| `Restored N pending timed rule kill(s)` | Pending quits were reloaded at daemon start |

### Best Practices

- **Audit before you enforce.** Ship the rule with `AUDIT` in the out-of-range
  slot, read the events for a week, then change it to `BLOCKLIST`.

- **Pick the time zone deliberately.** Leave `tz` off for anything that means
  "the working day", and name a zone for anything that has to be the same
  instant everywhere.

- **Reach for an authorization prompt before a hard block.** An out-of-range
  `require_touchid_with_cooldown_minutes(N)` keeps the exception path open, and
  every use is still recorded. Use
  `require_security_key_with_cooldown_minutes(N)` where the approval has to be a
  touch on a hardware key, or `require_presence_with_cooldown_minutes(N)` where
  either will do.

- **Warn people before you quit their work.** `kill_on_expiry()` on a short
  window gives a short warning. A window of an hour or more gives users real
  notice.

- **Scope by code signing identity.** As with any rule, a CDHash, Signing ID or
  Team ID identifier is much harder to sidestep than a binary path.

- **Roll out by tag.** Scope the rule to one tag first. Hosts on Santa older
  than 2026.8 silently do not receive it, so confirm your fleet's versions
  before relying on a window for coverage.

# Santa: Intro

Santa is a high-performance open-source security agent for macOS that provides
binary & file-access authorization and rich system event logging.

# Santa: Known limitations

- Santa only blocks execution (execve and variants); it doesn’t protect against
  dynamic libraries loaded with dlopen, libraries on disk that have been
  replaced, or libraries loaded using `DYLD_INSERT_LIBRARIES`.

- **Scripts:** Santa is written to ignore any execution that isn’t a binary.
  After weighing the administrative cost versus the benefit, we found it wasn’t
worthwhile to manage the execution of scripts. Additionally, several
applications make use of temporary scripts, and blocking these could cause
problems. We’re happy to revisit this (or at least make it an option) if it
would be useful to others.

- **Removable Media (e.g. USB Mass Storage) Blocking:** Santa’s removable media
  blocking feature only stops incidental data exfiltration, it is not meant as
  a hard control. It operates at the mount level. It cannot block:
   - Directly writing to an unmounted, but attached device

- **Network Mount Blocking:** Santa's network mount blocking feature requires
  macOS 15 or later. This feature is limited to Workshop customers.

- Metrics reported by Santa are not _currently_ in a format that is friendly to open-source solutions

# macOS Security and Privacy Guide: Basics

This guide is a collection of techniques for improving the security and privacy of macOS on [Apple silicon](https://support.apple.com/116943) Macs. It targets experienced users who want security practices commonly used by organizations, but is also suitable for novice users with an interest in privacy and security.

For organization-managed Macs, see the [macOS Security Compliance Project](https://github.com/usnistgov/macos_security), maintained by the [U.S. National Institute of Standards and Technology](https://en.wikipedia.org/wiki/National_Institute_of_Standards_and_Technology).

This guide is provided "as is" - without warranties of any kind. You are solely responsible for any consequences of following it.

- Basics
- Threat model
  - Assets
  - Adversaries
  - Capabilities
  - Mitigations
  - Example model
- Hardware
- Installing macOS
  - System activation
  - Apple Account
  - App Store
  - Virtualization
    - Apple containers
- First boot
- Admin and user accounts
  - Caveats
  - Setup
- Firmware
- FileVault
- Lockdown Mode
- Firewall
  - Application layer firewall
    - Stealth mode
    - Signed apps
    - Reload firewall
    - Get state
    - AirDrop
  - Third-party firewalls
  - Packet filter
    - Example pf config
    - Firewall commands
    - Block networks
- Services
- Siri Suggestions and Spotlight
- Homebrew
- DNS
  - DNS profiles
  - Hosts file
  - DNSCrypt
  - Dnsmasq
- Certificate authorities
- Privoxy
- Browser
  - Firefox
  - Chrome
  - Safari
  - Web browser privacy
- Tor
- VPN
  - WireGuard
- PGP/GPG
- Email
  - Thunderbird
- Messengers
  - XMPP
  - Signal
  - iMessage
- Malware
  - Downloading Software
  - App Sandbox
  - Hardened Runtime
  - Antivirus
  - Gatekeeper
- System Integrity Protection
- Metadata and artifacts
- Authentication
- Backup
  - Time Machine
  - GnuPG
  - Disk Utility
  - Other
- Wi-Fi
- SSH
- Physical access
- Monitoring
  - Logs
  - DTrace
  - Processes
  - Endpoint Security
  - Install History
  - Network
    - Wireshark
- Miscellaneous
  - Screensaver
  - Diagnostic data
  - Media player
  - File handlers
  - Finder options
  - Custom umask
  - Keyboard entry
  - Network hardening
  - Sudoers
- Related software
- Additional resources

---

Apply general security best practices:

- Create a threat model
  - Is your adversary a local eavesdropper, a criminal using common malware, or a well-funded and highly capable organization?
  - Define the threats or groups you are defending against and what they can realistically do.

- Keep the system and software up to date
  - Regularly install available updates for the operating system and all applications.
  - Updates are installed in [System Settings](https://support.apple.com/guide/mac-help/keep-your-mac-up-to-date-mchlpx1065) or with the [`softwareupdate`](https://ss64.com/mac/softwareupdate.html) command-line utility. Neither requires an Apple Account.
  - Subscribe to the [Apple security-announce](https://lists.apple.com/archives/list/security-announce@lists.apple.com/) mailing list or check [Apple security releases](https://support.apple.com/100100).

- Encrypt sensitive data
  - Enable [FileVault](https://support.apple.com/guide/mac-help/protect-data-on-your-mac-with-filevault-mh11785) to encrypt internal storage.
  - Use a [password manager](https://support.apple.com/105115) for account credentials and consider encrypting especially sensitive files separately.

- Ensure data availability
  - Create [regular backups](https://support.apple.com/104984) of critical data and be ready to [restore from a backup](https://support.apple.com/102551) in case of compromise.
  - [Encrypt backups](https://support.apple.com/guide/mac-help/keep-your-time-machine-backup-disk-secure-mh21241) before copying them to external media or third-party cloud storage. Alternatively, use a backup service that provides [end-to-end encryption](https://support.apple.com/guide/security/advanced-data-protection-for-icloud-sec973254c5f).
  - Verify backups by accessing them on a regular, scheduled basis.

- Click carefully
  - Ultimately, the security of a system depends heavily on the capabilities and habits of the person using and administering it.
  - Take care when installing new software: install it only from sources the developer identifies as official, such as their website or GitHub repository.

## Threat model

The most important step to meaningfully improve security and privacy is to create a [threat model](https://owasp.org/www-community/Threat_Modeling): a general description of what you want to protect, who might try to access it, how they could do so, and which controls are worth usability trade-offs. This creates an understanding of potential adversaries and their motivations, which leads to stronger defenses.

### Assets

Assets may include a phone, laptop, credentials, and personal information, such as browsing history.

List them in order of importance, starting with those most worth protecting.

### Adversaries

Define whom you are defending against. Start by defining the motivation each adversary might have to attack important assets. [Financial gain](https://www.verizon.com/business/resources/reports/dbir/) is a big motivator for many attackers, for example.

### Capabilities

For each adversary, list what they can and cannot do, ranking them from least to most capable. For example, a casual thief operates opportunistically: they will likely be defeated by basic controls, such as screen lock and encrypted storage with strong passwords. A more sophisticated and determined adversary may require fully powering off a device when not in use to clear credentials from memory and stronger authentication mechanisms.

### Mitigations

Choose the best mitigation for each threat. For example, avoid writing passwords on paper if a roommate might find them, or encrypt storage to protect its data if it is stolen.

Security should be balanced with usability: every mitigation should counter some adversarial capability to justify any inconvenience. Stop adding defenses when the remaining risks are acceptable for a situation. Revisit the model when devices, data, travel, work, or adversaries change.

### Example model

The following table is a simple example threat model for personal devices, including a Mac.

Adversary | Motivation | Capabilities | Mitigation
:-: | :-: | :-: | :-:
Roommate | See private chats or browsing history | Close proximity; can see screen or observe credentials | Use biometric (fingerprint or face) authentication, use privacy screen, keep phone locked when not using it
Thief | Unlock phone and steal personal info and drain bank accounts, sell phone for money | Observe password being entered, steal logged-in device left unattended | Maintain physical custody of device at all times, lock devices when not in use, avoid typing password in public view, use Find My or similar services to track or remotely disable stolen devices
Criminal | Financial gain | Social engineering (tricking a user into revealing information or taking unsafe actions), readily-available malware, password reuse, exploiting vulnerabilities | Sandbox software, enable OS security features, maintain software updates automatically
Corporation | Marketing based on user data | Telemetry and behavioral data collection | Block network connections, reset device-specific identifiers, avoid adding payment data
Nation State/APT | Targeted surveillance | Passive surveillance of internet infrastructure, advanced encryption analysis | Use open-source software, strong diceware credentials, hardware with secure element, shut down devices when not in use, tripwire/honeypot/[canary tokens](https://canarytokens.org/) alerts

Read more about [threat modeling](https://www.netmeister.org/blog/threat-model-101.html).

## Hardware

[Apple silicon hardware](https://support.apple.com/guide/security/hardware-security-overview-secf020d1074/1/web/1) provides hardware-backed security features, including Secure Enclave-based key protection and stronger boot security options. They are generally the preferred platform for the protections discussed in this guide.

Some Intel-based Macs, especially certain models with [T2-era hardware](https://en.wikipedia.org/wiki/Apple_T2), are affected by hardware vulnerabilities that cannot be fully fixed by a macOS update alone.

Avoid non-Apple hardware running macOS and systems that do not support the latest macOS release, as Apple does not [patch all vulnerabilities](https://support.apple.com/guide/deployment/about-software-updates-depc4c80847a) in legacy versions.

Apple accessories generally receive firmware updates through macOS and support current [Bluetooth security features](https://support.apple.com/guide/security/bluetooth-security-sec82597d97e/web). For example, [Bluetooth Low Energy](https://en.wikipedia.org/wiki/Bluetooth_Low_Energy) (BLE) Privacy uses rotating device addresses to reduce tracking; third-party accessories may not support this feature.

## Installing macOS

There are several ways to [install macOS](https://support.apple.com/102662).

Install the latest supported version of macOS; newer versions of macOS include security fixes and other improvements not available in previous releases.

### System activation

During installation, Apple silicon Macs contact Apple activation services to confirm that the device is not reported [lost or stolen](https://support.apple.com/102541). Read about [how this process works](https://support.apple.com/guide/security/localpolicy-signing-key-creation-management-sec1f90fbad1).

### Apple Account

An [Apple Account](https://www.apple.com/legal/privacy/data/en/apple-id/) is optional for basic macOS use but required for the App Store and many Apple services. Review [data privacy settings](https://support.apple.com/102651) before enabling features.

Enable [end-to-end encryption](https://support.apple.com/guide/security/advanced-data-protection-for-icloud-sec973254c5f/web) for iCloud and review [Apple Account data](https://support.apple.com/102283).

### App Store

The [App Store](https://en.wikipedia.org/wiki/Mac_app_store) is a software distribution platform where applications are [reviewed](https://developer.apple.com/app-store/review/guidelines) by Apple.

App Store applications are generally required to use [App Sandbox](https://developer.apple.com/documentation/security/app_sandbox/protecting_user_data_with_app_sandbox) and [Hardened Runtime](https://developer.apple.com/documentation/security/hardened_runtime) (security features restricting what apps can do, making some attacks more difficult). It also offers automatic software updates.

Using the App Store requires an Apple Account, which may have privacy implications because software downloads and related account activity is linked.

### Virtualization

Virtualization enables another operating system to run in an isolated virtual machine. On [Apple silicon](https://developer.apple.com/documentation/virtualization), macOS can run supported macOS guests and Windows 11 for ARM using apps such as the following:

- [UTM](https://mac.getutm.app/) - Follow the [documentation](https://docs.getutm.app/guest-support/macos) to create macOS and other virtual machines.
- [VirtualBuddy](https://github.com/insidegui/VirtualBuddy) - Application for virtualizing macOS 12+ on Apple silicon.
- [Bushel](https://getbushel.app/) - A lightweight, free app. On first launch, select "Ask App Not to Track".
- [VMware Fusion](https://knowledge.broadcom.com/external/article/315638/download-and-install-vmware-fusion.html) - Now free under Broadcom. Clean UI, easy macOS setup, and supports Windows 11 ARM.
- [tart (CLI)](https://tart.run/) - Command‑line application installed with Homebrew.
- [Parallels](https://www.parallels.com/) - Paid option with strong integration.

> [!WARNING]
> VMware requires a Broadcom account and acceptance of agreements before download.
> Parallels requires an account, payment details, and other data - see the [privacy notice](https://my.parallels.com/data_reminder).

#### Apple containers

[Apple Container](https://github.com/apple/container) is a command-line tool for running Linux containers on macOS. Unlike container runtimes that share a single Linux virtual machine, Apple Container runs each container in an isolated, lightweight virtual machine using macOS virtualization capabilities. This provides a stronger isolation boundary between workloads and the host operating system.

## First boot

When macOS starts for the first time, **Setup Assistant** requires the creation of a primary account.

Set a [long and unique password](https://www.eff.org/dice). Leave the password hint field blank.

Avoid personally identifiable names: the computer name (such as "John Appleseed's MacBook") may be visible to other devices on local networks through sharing and discovery services.

The system name can be configured in **System Settings > About** or with [`scutil`](https://ss64.com/mac/scutil.html) commands:

```bash
sudo scutil --set ComputerName MacBook
sudo scutil --set HostName MacBook
sudo scutil --set LocalHostName MacBook
```

## Admin and user accounts

The first account created is an administrator account. Administrators can change system-wide settings and run commands with [sudo](https://en.wikipedia.org/wiki/Sudo), which temporarily grants elevated privileges. Any program the administrator runs could obtain the same access; sudo may also have [vulnerabilities](https://bogner.sh/2014/03/another-mac-os-x-sudo-password-bypass/).

It is considered [best practice](https://help.apple.com/machelp/mac/10.12/index.html#/mh11389) to use a standard account for daily work and reserve an administrator account for system changes that require elevated privileges.

It is not required to ever log in with the admin account via the macOS login screen. When a Terminal command requires administrator privileges, the system will prompt for authentication and Terminal continues using those privileges. To that end, Apple provides [recommendations](https://support.apple.com/102099) for hiding the admin account and its home directory.

### Caveats

- Only administrators can install applications in the system-wide `/Applications` directory. Finder and Installer ask a standard user to enter an administrator's credentials when approval is required. Some applications can instead be installed in `~/Applications`; applications which do not require admin access should be installed in the user directory. App Store applications are still installed in `/Applications` and require no additional authentication.
- A standard user usually is not authorized to use `sudo`. When administrator privileges are required, macOS prompts for an administrator's credentials, or the task can be run from an administrator account.
- System Settings and several system utilities (e.g., Wi-Fi Diagnostics) require administrator permission for full functionality. Some System Settings need to be unlocked by selecting the lock icon. Some applications will simply prompt for authentication upon opening, others must be opened by an admin account directly to access all functions (e.g., Console).
- Some third-party applications assume the current user is an administrator and will not work from a standard account.
- See [issue 167](https://github.com/drduh/macOS-Security-and-Privacy-Guide/issues/167) for additional considerations.

### Setup

Accounts can be created and managed in System Settings.

On existing systems, it is generally easier to create a second administrator account first, then change the original account to a standard account. Newly-installed systems should instead add a standard account after setup.

Demoting an account can be done from the new admin account in System Settings.

See also [this post](https://superuser.com/a/395738) for more information about how macOS determines group membership.

## Firmware

Verify that firmware security is set to [Full Security](https://support.apple.com/guide/mac-help/mchl768f7291/mac) to prevent tampering with the system. This is the default setting.

## FileVault

Apple silicon Macs use hardware-backed storage encryption by default. [FileVault](https://support.apple.com/guide/mac-help/protect-data-on-your-mac-with-filevault-mh11785/mac) additionally requires an authorized user's password to unlock the startup volume after restart.

On Apple silicon, FileVault authorization also protects the [firmware](https://support.apple.com/102384), which prevents booting from anything other than the designated startup disk, accessing [Recovery](https://support.apple.com/guide/mac-help/macos-recovery-a-mac-apple-silicon-mchl82829c17/15.0/mac/15.0#mchl5abfbb29), and [reviving](https://support.apple.com/108900) it with device firmware update (DFU) mode.

FileVault will prompt to set a recovery key, which should be stored in a safe location if used. FileVault also offers an option to use iCloud for recovery.

Confirm FileVault state:

```bash
fdesetup status
```

## Lockdown Mode

[Lockdown Mode](https://support.apple.com/105120) significantly reduces attack surface by disabling system and application features commonly exploited in sophisticated attacks.

When Lockdown Mode is enabled, Safari has an option to [exclude trusted websites](https://ssd.eff.org/module/how-to-enable-lockdown-mode-on-iphone) from restrictions.

Confirm Lockdown Mode state:

```bash
sysctl -n security.mac.lockdown_mode_state 2>/dev/null |
  awk '{print "Lockdown Mode: " ($1 == 1 ? "ON" : "OFF")}'
```

## Firewall

There are several types of firewalls available for macOS.

> [!NOTE]
> If malware gains administrator control, it may disable or bypass firewall policies; do not rely on a local firewall as strong protection against a full system compromise.

### Application layer firewall

The built-in firewall provides basic protection by controlling incoming network connections to applications. It does not monitor or block outgoing connections.

It can be controlled by the **Firewall** tab of **Network** in **System Settings**, or with the following command:

```bash
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --setglobalstate on
```

#### Stealth mode

Attackers frequently scan networks to identify systems to target. When [stealth mode](https://support.apple.com/guide/mac-help/use-stealth-mode-to-keep-your-mac-more-secure-mh17133/mac) is enabled, responses are not sent to connection attempts from closed ports, making the system more difficult to detect.

Enable stealth mode:

```bash
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --setstealthmode on
```

#### Signed apps

By default, the firewall allows incoming connections for software signed by Apple or an identified developer. Disabling these exceptions causes macOS to ask before such applications can accept incoming connections:

```bash
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --setallowsigned off
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --setallowsignedapp off
```

#### Reload firewall

After changing settings with `socketfilterfw`, reload the firewall service to apply the new configuration:

```bash
sudo pkill -HUP socketfilterfw
```

#### Get state

Confirm firewall state:

```bash
for firewallFlag in \
  --getglobalstate \
  --getblockall \
  --getallowsigned \
  --getstealthmode \
  --listapps
do /usr/libexec/ApplicationFirewall/socketfilterfw "$firewallFlag"
done
```

Or using [system profiler](https://ss64.com/mac/system_profiler.html):

```bash
system_profiler SPFirewallDataType
```

#### AirDrop

Enabling the application layer firewall and disabling incoming connections for built-in software prevents [AirDrop](https://support.apple.com/119857) from functioning. For AirDrop to work, grant `sharingd` and `rapportd` firewall exceptions:

```bash
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --add /usr/libexec/rapportd
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --add /usr/libexec/sharingd
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --unblockapp /usr/libexec/rapportd
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --unblockapp /usr/libexec/sharingd
```

### Third-party firewalls

Applications such as [Little Snitch](https://www.obdev.at/products/littlesnitch/index.html), [Radio Silence](https://radiosilenceapp.com/), and [LuLu](https://objective-see.com/products/lulu.html) provide a balance between usability and security.

These programs are capable of monitoring and blocking both incoming and outgoing connections. However, they may require a closed-source [system extension](https://support.apple.com/HT210999).

If frequent allow-or-block prompts are overwhelming, temporarily allow connections while also recording them ([Silent Allow mode](https://help.obdev.at/littlesnitch6/concepts-opmodes) in Little Snitch). Review the configuration to understand and control network activity.

### Packet filter

macOS also includes [pf](https://en.wikipedia.org/wiki/PF_(firewall)), a packet-filtering firewall configured from the command line. It is powerful but considerably more complex than the built-in application firewall.

pf can also be controlled with a graphical application such as [Murus](https://www.murusfirewall.com/).

Many [books](https://nostarch.com/book-of-pf-4e) and [guides](https://www.openbsd.org/faq/pf/) cover the pf firewall. The following example shows how to configure a basic policy.

#### Example pf config

Add the following example rules to a file such as `pf.rules`:

```console
# Define interface
wifi = "en0"

# Global options
set block-policy drop
set skip on lo0
set state-policy if-bound
set ruleset-optimization none

# Normalize
scrub in on $wifi all fragment reassemble

# Define tables
table <blocklist> persist

# Deny and log blocked traffic
block log all

# Drop outbound with spoofed sources
block return out log quick on $wifi from ! ($wifi)

# Enforce blocklist
block drop   in  log quick from <blocklist>
block return out log quick to   <blocklist>

# Allow DHCP
pass out quick on $wifi proto udp from any port 68 to any port 67
pass in  quick on $wifi proto udp from any port 67 to any port 68

# Allow outbound TCP
pass out on $wifi proto tcp from ($wifi) to any

# Allow outbound UDP
pass out on $wifi proto udp from ($wifi) to any

# Allow outbound ICMP (ping)
pass out on $wifi proto icmp from ($wifi) to any
```

An advanced example of configuring pf is available in [config/pf.rules](https://github.com/drduh/macOS-Security-and-Privacy-Guide/blob/main/config/pf.rules).

#### Firewall commands

To control the firewall:

Command | Task
-: | :-
`sudo pfctl -e -f pf.rules` | enable firewall with configuration file
`sudo pfctl -t blocklist -T add 1.2.3.4` | add IPv4 address to blocklist table
`sudo pfctl -d` | disable firewall

To monitor the firewall:

Command | Task
-: | :-
`sudo pfctl -t blocklist -T show` | show blocklist
`sudo pfctl -s rules` | show active rules
`sudo pfctl -s states` | show state table
`sudo ifconfig pflog0 create` | create packet log interface
`sudo tcpdump -ni pflog0` | monitor blocked packets

#### Block networks

pf can block ranges of network addresses, for example to an entire organization. Query [Merit RADb](https://www.radb.net/) for the list of networks in use by an [autonomous system](https://en.wikipedia.org/wiki/Autonomous_system_(Internet)) (a large network operated by a single organization), such as [Facebook](https://ipinfo.io/AS32934):

```bash
whois -h whois.radb.net '!gAS32934'
```

Add the returned list of networks to the blocklist:

```bash
sudo pfctl -t blocklist -T add $(whois -h whois.radb.net '!gAS32934' | sed -n '2p')
```

Confirm the addresses were added:

```console
$ sudo pfctl -t blocklist -T show
No ALTQ support in kernel
ALTQ related functions disabled
   31.13.24.0/21
   31.13.64.0/24
   157.240.0.0/16
   ...
```

Confirm network traffic is blocked to those addresses (DNS requests will still work):

```console
$ dig a +short facebook.com
157.240.2.35

$ curl --connect-timeout 5 -I https://facebook.com/
*   Trying 157.240.2.35...
* TCP_NODELAY set
* Connection timed out after 5002 milliseconds
* Closing connection 0
curl: (28) Connection timed out after 5002 milliseconds

$ sudo tcpdump -tqni pflog0 'host 157.240.2.35'
IP 192.168.1.1.62771 > 157.240.2.35.443: tcp 0
IP 192.168.1.1.62771 > 157.240.2.35.443: tcp 0
IP 192.168.1.1.62771 > 157.240.2.35.443: tcp 0
```

The firewall drops the initial packets needed to start the [TCP connection](https://en.wikipedia.org/wiki/Transmission_Control_Protocol#Connection_establishment), so the connection times out.

See [drduh/config/scripts/pf-blocklist.sh](https://github.com/drduh/config/blob/main/scripts/pf-blocklist.sh) for more inspiration.

## Services

Many system and user background services are managed by [launchd](https://en.wikipedia.org/wiki/Launchd).

Administrator accounts can modify services and extensions in [System Settings](https://support.apple.com/guide/mac-help/change-login-items-settings-mtusr003).

Command | Task
-: | :-
`launchctl list` | view user jobs
`sudo launchctl list` | view system jobs
`launchctl list com.apple.Finder` | examine a service
`systemextensionsctl list` | list system extensions
`ls /System/Library/LaunchDaemons` | list system daemons
`ls /System/Library/LaunchAgents` | list system agents

To read a service configuration:

```bash
defaults read /System/Library/LaunchAgents/com.apple.Finder
```

> [!IMPORTANT]
> System services are protected by [SIP](https://github.com/drduh/macOS-Security-and-Privacy-Guide#system-integrity-protection); disabling SIP to modify system services can compromise security and cause system instability.

To view the status of services:

```bash
find /var/db/com.apple.xpc.launchd \
  -type f -print -exec defaults read {} \; 2>/dev/null
```

See [script management with launchd](https://support.apple.com/guide/terminal/script-management-with-launchd-apdc6c1077b-5d5d-4d35-9c19-60f2397b2369) and [launchd.info](https://launchd.info/) for more information.

## Siri Suggestions and Spotlight

Siri Suggestions and Spotlight may send some queries or usage information to Apple, depending on the enabled features.
In System Settings, review Siri and Spotlight options and disable online suggestions or configure categories to exclude from indexing or suggestion. Review Apple's [Search & Privacy policy](https://www.apple.com/legal/privacy/data/en/siri-suggestions-search/) for more information.

## Homebrew

If a program is not available through the App Store, consider using [Homebrew](https://brew.sh/).

> [!IMPORTANT]
> Some Homebrew installation or management workflows may prompt for App Management or [Full Disk Access](https://eclecticlight.co/2025/11/08/explainer-permissions-privacy-and-tcc/). Grant these permissions only when they are fully understood and necessary.

Periodically run `brew upgrade` on trusted and secure networks to install software updates. To get information on a package before installation, run `brew info <package>` and review its formula online. Enable [additional security options](https://github.com/drduh/macOS-Security-and-Privacy-Guide/issues/138), such as `HOMEBREW_NO_INSECURE_REDIRECT=1`

According to [Homebrew's Anonymous Analytics](https://docs.brew.sh/Analytics), Homebrew collects anonymous usage analytics and reports them to a self-hosted [InfluxDB](https://en.wikipedia.org/wiki/InfluxDB) instance.

To opt out of Homebrew analytics, run `brew analytics off` or set `HOMEBREW_NO_ANALYTICS=1` in the shell startup file.

## DNS

### DNS profiles

macOS supports configuration profiles to set encrypted DNS, filtering, and [DNSSEC](https://en.wikipedia.org/wiki/Domain_Name_System_Security_Extensions) options.

DNS profiles can be [created](https://dns.notjakob.com/) or obtained from providers such as [Quad9](https://docs.quad9.net/Setup_Guides/MacOS/Big_Sur_and_later_(Encrypted)/#download-profile), [AdGuard](https://adguard-dns.io/en/public-dns.html) and [NextDNS](https://nextdns.io/).

### Hosts file

Use the [hosts file](https://en.wikipedia.org/wiki/Hosts_(file)) to block domains associated with malware, advertising, and other unwanted services.

To block a domain by [A record](https://en.wikipedia.org/wiki/List_of_DNS_record_types), append any one of the following lines to `/etc/hosts`:

```
0 example.com
0.0.0.0 example.com
127.0.0.1 example.com
```

> [!NOTE]
> IPv6 uses AAAA records rather than A records: to override IPv6 name resolution, include a line such as `::1 example.com`.

Many domain lists are available online. Before appending one to `/etc/hosts`, ensure each entry begins with `0`, `0.0.0.0`, or `127.0.0.1`, and retain the `127.0.0.1 localhost` entry.

Popular hosts lists include:
- [StevenBlack/hosts](https://github.com/StevenBlack/hosts)
- [Sinfonietta/hostfiles](https://github.com/Sinfonietta/hostfiles)
- [someonewhocares.org](https://someonewhocares.org/hosts/zero/hosts)

To download and append a list to the hosts file, use the [tee](https://man7.org/linux/man-pages/man1/tee.1.html) command:

```bash
curl https://raw.githubusercontent.com/StevenBlack/hosts/master/hosts |
  sudo tee -a /etc/hosts
```

Little Snitch also supports [blocklists](https://help.obdev.at/littlesnitch6/lsc-blocklists).

### DNSCrypt

To encrypt DNS traffic, consider [DNSCrypt/dnscrypt-proxy](https://github.com/DNSCrypt/dnscrypt-proxy). When configured with a trusted resolver, DNSCrypt encrypts DNS queries. DNSSEC can additionally validate signed DNS responses where supported.

Install DNSCrypt from Homebrew and follow the instructions to configure and start `dnscrypt-proxy`:

```bash
brew install dnscrypt-proxy
```

When using DNSCrypt with Dnsmasq, locate the DNSCrypt configuration file by running:

```bash
brew info dnscrypt-proxy | grep dnscrypt-proxy.toml | head -1
```

This command should display a path such as `/opt/homebrew/etc/dnscrypt-proxy.toml`.

By default, dnscrypt-proxy listens on `127.0.0.1:53` and sends queries to one or more configured DNS providers. Modify the configuration and change `listen_addresses` to use a port other than 53, such as 5300:

```toml
listen_addresses = ['127.0.0.1:5300', '[::1]:5300']
```

Start DNSCrypt:

```bash
sudo brew services restart dnscrypt-proxy
```

Confirm DNSCrypt is running:

```console
$ sudo lsof +c 15 -Pni UDP:5300
COMMAND          PID   USER   FD   TYPE             DEVICE SIZE/OFF NODE NAME
dnscrypt-proxy 15244 nobody    7u  IPv4 0x1337f85ff9f8beef      0t0  UDP 127.0.0.1:5300
dnscrypt-proxy 15244 nobody   10u  IPv6 0x1337f85ff9f8beef      0t0  UDP [::1]:5300
dnscrypt-proxy 15244 nobody   12u  IPv4 0x1337f85ff9f8beef      0t0  UDP 127.0.0.1:5300
dnscrypt-proxy 15244 nobody   14u  IPv6 0x1337f85ff9f8beef      0t0  UDP [::1]:5300
```

Additionally, these pf rules block conventional DNS traffic to port 53 outside the loopback interface, to reduce the risk of [DNS leaks](https://dnsleaktest.com/):

```console
block drop quick on !lo0 proto udp from any to any port = 53
block drop quick on !lo0 proto tcp from any to any port = 53
```

### Dnsmasq

[dnsmasq](https://thekelleys.org.uk/dnsmasq/doc.html) can cache replies, prevent upstream queries for unqualified names, or even block entire top-level domains.

Use it in combination with DNSCrypt to encrypt DNS traffic.

If you do not use DNSCrypt, at minimum choose a DNS resolver other than the one provided by the ISP. Two popular alternatives are [Google DNS](https://developers.google.com/speed/public-dns/) and [OpenDNS](https://www.opendns.com/home-internet-security/).

Install Dnsmasq:

```bash
brew install dnsmasq
```

Download and edit [drduh/config/dnsmasq.conf](https://github.com/drduh/config/blob/main/dnsmasq.conf) or the default configuration file.

See [drduh/config/domains](https://github.com/drduh/config/tree/main/domains) for example domain lists that can be added to block specific destinations.

Install and start the program (sudo is required to bind to [privileged port](https://unix.stackexchange.com/questions/16564/why-are-the-first-1024-ports-restricted-to-the-root-user-only) 53):

```bash
sudo brew services start dnsmasq
```

To set dnsmasq as the local DNS server, open **System Settings** > **Network** and select the network connection currently in use (such as Wi-Fi), then open the **DNS** tab, select **+**, and add `127.0.0.1`, or use:

```bash
sudo networksetup -setdnsservers "Wi-Fi" 127.0.0.1
```

Confirm Dnsmasq is configured:

```console
$ scutil --dns | head
DNS configuration

resolver #1
  search domain[0] : whatever
  nameserver[0] : 127.0.0.1
  flags    : Request A records, Request AAAA records
  reach    : 0x00030002 (Reachable,Local Address,Directly Reachable Address)

$ networksetup -getdnsservers "Wi-Fi"
127.0.0.1
```

> [!NOTE]
> Some VPN applications override DNS settings on connect. See [issue 24](https://github.com/drduh/macOS-Security-and-Privacy-Guide/issues/24) and [drduh/config/scripts/macos-dns.sh](https://github.com/drduh/config/blob/main/scripts/macos-dns.sh).

## Certificate authorities

macOS includes a set of trusted root certificate authorities (CAs) operated by corporations, governments and other organizations from around the world. A trusted CA can issue certificates that macOS and browsers may accept for HTTPS connections, making the root CA store a critical part of the system's trust boundary.

Inspect **System Roots** to understand the Apple-provided trusted root store using [Keychain Access](https://support.apple.com/guide/keychain-access/welcome/mac) or the [`security`](https://ss64.com/mac/security.html) command-line tool and `/System/Library/Keychains/SystemRootCertificates.keychain` file. Keychain Access can also be launched with the command:

```bash
open -a "Keychain Access"
```

Also review any certificates that may have been added by a user, administrator, VPN client, security product, or mobile device management application in the **login**, **Local Items**, and **System** keychains.

To disable a selected certificate, modify its Trust setting to **Never Trust** and close the window to confirm. Doing so may reduce the risk of [MITM](https://wikipedia.org/wiki/Man-in-the-middle_attack) attacks, in which a fraudulent certificate is used to [silently intercept](https://en.wikipedia.org/wiki/DigiNotar#Issuance_of_fraudulent_certificates) encrypted traffic.

> [!WARNING]
> Removing or modifying certificate authority trust settings can break websites, software updates, enterprise networks, VPNs, captive portals, and other services.

See Apple's [available trusted certificates](https://support.apple.com/103723) and [blocked certificates](https://support.apple.com/103247#blocked) lists for current trust-store information.

## Privoxy

Consider using [Privoxy](https://www.privoxy.org/) as a local proxy to filter web traffic.

Install and start Privoxy using Homebrew:

```bash
brew install privoxy
brew services start privoxy
```

Alternatively, a signed installation package for Privoxy is available from [their website](https://www.privoxy.org/sf-download-mirror/Macintosh%20%28OS%20X%29/) or [Sourceforge](https://sourceforge.net/projects/ijbswa/files/Macintosh%20%28OS%20X%29/). The signed package is [more secure](https://github.com/drduh/macOS-Security-and-Privacy-Guide/issues/65) than the Homebrew version and receives support from the Privoxy project.

By default, Privoxy listens on local TCP port 8118.

Set the system **HTTP** proxy for the active network interface to `127.0.0.1` and port `8118`:

```bash
sudo networksetup -setwebproxy "Wi-Fi" 127.0.0.1 8118
```

Set the system **HTTPS** proxy:

```bash
sudo networksetup -setsecurewebproxy "Wi-Fi" 127.0.0.1 8118
```

The proxy can also be set in **System Settings** > **Network** > **Details** > **Proxies**.

Confirm the proxy is set:

```console
$ scutil --proxy
<dictionary> {
  ExceptionsList : <array> {
    0 : *.local
    1 : 169.254/16
  }
  FTPPassive : 1
  HTTPEnable : 1
  HTTPPort : 8118
  HTTPProxy : 127.0.0.1
  HTTPSEnable : 1
  HTTPSPort : 8118
  HTTPSProxy : 127.0.0.1
}
```

Although most web traffic is encrypted, Privoxy can still filter many requests by hostname when traffic is configured to use the proxy. For example, the following rules block all traffic except traffic to .net, github.com, and Apple domains:

```console
{ +block{all} }
.

{ -block }
.apple.
.github.com
.net
```

To block Facebook domains:

```console
{ +block{facebook} }
.cdninstagram.
.facebook*.
.fb.
.fbcdn*.
.fbinfra.
.fbsbx.
.fbstatic*.
.fbsv.
.fburl.
.instagr.am
.tfbnw.
.thefacebook.
fb*.akamaihd.net
```

See [drduh/config/privoxy/config](https://github.com/drduh/config/blob/main/privoxy/config) and [drduh/config/privoxy/user.action](https://github.com/drduh/config/blob/main/privoxy/user.action) for additional Privoxy examples. Privoxy does **not** need to be restarted after editing filter rules.

To verify traffic is blocked or redirected, use [curl](https://en.wikipedia.org/wiki/CURL) or open the Privoxy interface at <http://p.p> in a browser:

```console
$ ALL_PROXY=127.0.0.1:8118 curl example.com -IL | head
HTTP/1.1 403 Request blocked by Privoxy
Content-Length: 9001
Content-Type: text/html
Cache-Control: no-cache
Pragma: no-cache

$ ALL_PROXY=127.0.0.1:8118 curl github.com -IL | head
HTTP/1.1 302 Local Redirect from Privoxy
Location: https://github.com/
Content-Length: 0

HTTP/1.1 200 Connection established

HTTP/2 200
content-type: text/html; charset=utf-8
```

> [!NOTE]
> Applications and services can ignore the proxy settings. pf rules can redirect traffic through a proxy without configuring each application separately.

## Browser

Web browsers create significant security and privacy risks because they routinely download and run complex, untrusted content from the Internet, including JavaScript, media and documents.

A key browser security boundary is the [same-origin policy](https://en.wikipedia.org/wiki/Same-origin_policy) (SOP), which prevents one website from reading another website's data. A bypass can expose data or actions from other sites in the same browser profile.

Some browser attacks rely on convincing the user to install software, grant permissions, or use a malicious extension. Be especially careful with unexpected downloads, extension prompts, and requests to run commands in Terminal.

Browser extensions also pose a significant security risk: a malicious or poorly-made extension can compromise everything in the browser, including credentials. The use of browser extensions should be limited to critically necessary ones, published by trustworthy developers only.

Use separate browser profiles for different identities and purposes. If practical, disable JavaScript and only allow it on trusted sites using browser site permissions.

[Mozilla Firefox](https://www.firefox.com/), [Google Chrome](https://www.google.com/chrome), [Safari](https://www.apple.com/safari), and [Tor Browser](https://www.torproject.org/download) are popular browsers, each with unique features and individual purposes.

### Firefox

Firefox modernized major parts of its codebase through the [Quantum](https://wiki.mozilla.org/Quantum) and [Photon](https://wiki.mozilla.org/Firefox/Photon/Updates) projects. Quantum includes moving some components from C++ to [Rust](https://rust-lang.org/), a programming language designed to improve memory safety and concurrency safety.

Firefox offers a comparable security model to Chrome, including a [bug bounty program](https://www.mozilla.org/security/bug-bounty/) for responsible disclosure of vulnerabilities. Firefox follows a four-week release cycle.

See [drduh/config/firefox.user.js](https://github.com/drduh/config/blob/main/firefox.user.js) and [arkenfox/user.js](https://github.com/arkenfox/user.js) for recommended configurations. Also see [NoScript](https://noscript.net/), an extension which allows selective script blocking.

Firefox [focuses on user privacy](https://www.mozilla.org/firefox/privacy). It supports [tracking protection](https://developer.mozilla.org/docs/Web/Privacy/Firefox_tracking_protection) in Private Browsing mode. The tracking protection can be enabled for the default account, although it may break the browsing experience on some websites. Firefox in Strict tracking protection mode will [randomize fingerprints](https://support.mozilla.org/kb/firefox-protection-against-fingerprinting) to defend against tracking. Firefox offers separate user [profiles](https://support.mozilla.org/kb/profile-manager-create-remove-switch-firefox-profiles). Browsing can also be delineated with [Multi-Account Containers](https://support.mozilla.org/kb/containers).

Firefox only supports Web Extensions through the [WebExtension API](https://developer.mozilla.org/docs/Mozilla/Add-ons/WebExtensions), which is very similar to Chrome. Submission of Web Extensions in Firefox is free. Web Extensions in Firefox most of the time are open-source, although certain Web Extensions are proprietary.

### Chrome

[Google Chrome](https://www.google.com/chrome/) is based on the open-source [Chromium project](https://www.chromium.org/). Chrome includes some proprietary components, automatic updates, a PDF viewer, media-codec support, crash reporting, and Google account integration. Review Chrome privacy settings and Google privacy policies for more information.

Chrome offers account sync between multiple devices, including credentials; the data is encrypted with the account password.

Chrome has the largest share of global usage and is the preferred target platform for the majority of developers. Major technologies are based on Chrome's open-source components, such as [node.js](https://nodejs.org/) which uses [Chrome's V8](https://developers.google.com/v8) Engine and the [Electron](https://electron.atom.io/) framework, which is based on Chromium and node.js. Chrome's vast user base makes it the most attractive target for threat actors and security researchers. Despite constant attacks, Chrome has retained an impressive security track record over the years. This is not a small feat.

Chrome offers [separate profiles](https://www.chromium.org/user-experience/multi-profiles), [robust sandboxing](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/design/sandbox.md), [frequent updates](https://chromereleases.googleblog.com/), and carries [impressive credentials](https://www.chromium.org/Home/chromium-security/brag-sheet). In addition, Google offers a very lucrative [bounty program](https://bughunters.google.com/about/rules/5745167867576320/chrome-vulnerability-reward-program-rules) for reporting vulnerabilities, along with its own [Project Zero](https://googleprojectzero.blogspot.com/) team. This means that a large number of highly talented and motivated people are constantly auditing and securing Chrome code.

Consider disabling V8 optimization (JavaScript-engine performance features) in browser settings - see [this explanation](https://microsoftedge.github.io/edgevr/posts/Super-Duper-Secure-Mode) for the security trade-offs.

Block trackers with [uBlock Origin Lite](https://chromewebstore.google.com/detail/ublock-origin-lite/ddkjiahejlhfcafbddmgiahcphecmpfh).

Disable [DNS prefetching](https://www.chromium.org/developers/design-documents/dns-prefetching) (see [DNS Prefetching and Its Privacy Implications](https://www.usenix.org/legacy/event/leet10/tech/full_papers/Krishnan.pdf)). Chrome [may attempt](https://github.com/drduh/macOS-Security-and-Privacy-Guide/issues/350) to resolve DNS using Google's `8.8.8.8` and `8.8.4.4` public nameservers.

See [Chromium Security](https://www.chromium.org/Home/chromium-security) and [Chromium Privacy](https://www.chromium.org/Home/chromium-privacy) for more information. Read [Google's privacy policy](https://policies.google.com/privacy) to understand how personal information is collected and used.

### Safari

[Safari](https://www.apple.com/safari) is Apple's built-in browser and is integrated with macOS, providing battery efficiency improvements on Apple hardware.

Safari has both open-source and proprietary components. Safari is based on the open-source Web Engine [WebKit](https://webkit.org/), which is ubiquitous among the macOS ecosystem. WebKit is used by Apple apps such as Mail, Books, and the App Store. Chrome's [Blink](https://www.chromium.org/blink) engine is a fork of WebKit and both engines share a number of similarities.

Safari includes some features that can improve security and privacy. [Content blockers](https://webkit.org/blog/3476/content-blockers-first-look) enable the creation of content blocking rules without using JavaScript. This rule based approach greatly improves memory use, security, and privacy. Safari 11 introduced [Intelligent Tracking Prevention](https://webkit.org/blog/7675/intelligent-tracking-prevention), which removes tracking data stored in Safari after a period of non-interaction by the user from the tracker's website. Safari can randomize the browser fingerprint to reduce tracking. Safari does not support certain features such as WebUSB or the Battery API intentionally for security and privacy reasons. Private tabs in Safari have isolated cookies and cache that is destroyed when you close the tab. Safari also supports Profiles which are equivalent to Firefox's Multi-Account Containers for separating cookies and browsing. Safari can be made significantly more secure with lockdown mode, which can be disabled per-site. Read more about [tracking prevention](https://webkit.org/tracking-prevention/) in Safari.

Web Extensions in Safari have an additional option to use native code in Safari's sandbox environment, in addition to Web Extension APIs. Web Extensions in Safari are also distributed through Apple App Store. App Store submission comes with the added benefit of Web Extension code being audited by Apple. On the other hand App Store submission comes at a steep cost. Yearly [developer subscription](https://developer.apple.com/support/compare-memberships) fee costs 100 USD (in contrast to Chrome's 5 USD fee and Firefox's free submission). The high cost is prohibitive for the majority of open-source developers. As a result, Safari has very few extensions to choose from. However, keep the high cost in mind when installing extensions. It is expected that most Web Extensions will have some way of monetizing usage to cover development costs. Avoid Web Extensions without open-source code available for review.

Safari syncs user preferences and passwords with [iCloud Keychain](https://support.apple.com/HT202303). Viewing a saved password requires authentication with the current device account password or another configured authentication method.

Safari implements new web features more slowly than Chrome or Firefox, but security patches are delivered promptly through system updates.

See also [el1t/uBlock-Safari](https://github.com/el1t/uBlock-Safari/wiki/Disable-hyperlink-auditing-beacon) to disable hyperlink auditing beacons.

### Web browser privacy

Websites infer information about the [browser and device](https://developer.mozilla.org/docs/Web/API/Navigator) from settings, fonts, screen size, language, IP address, and browser behavior. This information contributes to [browser fingerprinting](https://en.wikipedia.org/wiki/Device_fingerprint).

For more information about security-conscious browsing and what data is sent by the browser, see [HowTo: Privacy & Security Conscious Browsing](https://gist.github.com/atcuno/3425484ac5cce5298932), [browserleaks.com](https://browserleaks.com/), [Am I Unique?](https://amiunique.org/fingerprint) and [EFF Cover Your Tracks](https://coveryourtracks.eff.org/) resources.

To reduce cross-site tracking, block [third-party cookies](https://en.wikipedia.org/wiki/Third-party_cookies).

[WebRTC](https://en.wikipedia.org/wiki/WebRTC) may expose local network addresses and addresses associated with VPN connections. In Firefox and Chrome/Chromium, this feature can be disabled with [uBlock Origin](https://github.com/gorhill/uBlock/wiki/Prevent-WebRTC-from-leaking-local-IP-address). In Safari, Lockdown Mode also [disables WebRTC](https://www.sevarg.net/2022/07/20/ios16-lockdown-mode-browser-analysis).

## Tor

[Tor](https://en.wikipedia.org/wiki/Tor_(network)) is an anonymity network that can provide additional privacy while browsing. Tor Browser is a modified Firefox-based browser configured to use the Tor network.

Download Tor Browser from [Tor Project](https://www.torproject.org/download/), both `dmg` and `asc` files for [verification](https://support.torproject.org/tor-browser/getting-started/verifying-tor-browser/):

```console
$ cd ~/Downloads

$ file tor-browser-macos-*
tor-browser-macos-15.0.17.dmg:     XZ compressed data, checksum NONE
tor-browser-macos-15.0.17.dmg.asc: PGP signature Signature (old)

$ gpg --verify tor-browser-macos-*.asc
[...]
gpg: Can't check signature: No public key

$ gpg --auto-key-locate nodefault,wkd --locate-keys torbrowser@torproject.org
gpg: key 0x4E2C6E8793298290: public key "Tor Browser Developers (signing key) <torbrowser@torproject.org>" imported
gpg: Total number processed: 1
gpg:               imported: 1
pub   rsa4096/0x4E2C6E8793298290 2014-12-15 [C] [expires: 2027-07-15]
      Key fingerprint = EF6E 286D DA85 EA2A 4BA7  DE68 4E2C 6E87 9329 8290
uid                   [ unknown] Tor Browser Developers (signing key) <torbrowser@torproject.org>
sub   rsa4096/0x157432CF78A65729 2024-07-15 [S] [expires: 2026-10-26]
      Key fingerprint = CAAE 408A EBE2 288E 96FC  5D5E 1574 32CF 78A6 5729

$ gpg --verify tor-browser-macos-*.asc
gpg: assuming signed data in 'tor-browser-macos-15.0.17.dmg'
gpg: Signature made Sun Jun 28 15:35:20 2026 PDT
gpg:                using RSA key CAAE408AEBE2288E96FC5D5E157432CF78A65729
gpg: Good signature from "Tor Browser Developers (signing key) <torbrowser@torproject.org>" [unknown]
gpg: WARNING: This key is not certified with a trusted signature!
gpg:          There is no indication that the signature belongs to the owner.
Primary key fingerprint: EF6E 286D DA85 EA2A 4BA7  DE68 4E2C 6E87 9329 8290
     Subkey fingerprint: CAAE 408A EBE2 288E 96FC  5D5E 1574 32CF 78A6 5729
```

Make sure `Good signature from "Tor Browser Developers (signing key) <torbrowser@torproject.org>"` appears in the output. The warning is expected if you have not independently verified and locally trusted the signing key; it does not by itself mean the signature is invalid.

See [How can I verify Tor Browser's signature?](https://support.torproject.org/tbb/how-to-verify-signature/) for more information.

To finish installing Tor Browser, open the disk image and drag it to the Applications folder, or use the commands:

```bash
hdiutil mount tor-browser-macos-15.0.17.dmg
cp -r /Volumes/Tor\ Browser/Tor\ Browser.app/ ~/Applications/
```

Verify the application was signed by The Tor Project's Apple Developer ID (`MADPSAYN6T`):

```console
$ spctl --assess -vv ~/Applications/Tor\ Browser.app
/Users/user1/Applications/Tor Browser.app: accepted
source=Notarized Developer ID
origin=Developer ID Application: The Tor Project, Inc (MADPSAYN6T)

$ pkgutil --check-signature ~/Applications/Tor\ Browser.app
Package "Tor Browser.app":
   Status: signed by a certificate trusted by macOS
   Certificate Chain:
    1. Developer ID Application: The Tor Project, Inc (MADPSAYN6T)
       Expires: 2028-10-11 17:57:46 +0000
       SHA256 Fingerprint:
           76 3C 89 02 ED CB AD 8E 59 86 1E 93 D3 05 5B 28 F9 04 0C 96 03 8B
           16 28 9F 38 64 ED 53 45 B4 DA
       ------------------------------------------------------------------------
    2. Developer ID Certification Authority
       Expires: 2031-09-17 00:00:00 +0000
       SHA256 Fingerprint:
           F1 6C D3 C5 4C 7F 83 CE A4 BF 1A 3E 6A 08 19 C8 AA A8 E4 A1 52 8F
           D1 44 71 5F 35 06 43 D2 DF 3A
       ------------------------------------------------------------------------
    3. Apple Root CA
       Expires: 2035-02-09 21:40:36 +0000
       SHA256 Fingerprint:
           B0 B1 73 0E CB C7 FF 45 05 14 2C 49 F1 29 5E 6E DA 6B CA ED 7E 2C
           68 C5 BE 91 B5 A1 10 01 F0 24
```

The command `codesign` can also be used to examine an application's code signature:

```console
$ codesign -dvv ~/Applications/Tor\ Browser.app
Executable=/Users/user1/Applications/Tor Browser.app/Contents/MacOS/firefox
Identifier=org.torproject.torbrowser
Format=app bundle with Mach-O universal (x86_64 arm64)
CodeDirectory v=20500 size=805 flags=0x10000(runtime) hashes=14+7 location=embedded
Signature size=9054
Authority=Developer ID Application: The Tor Project, Inc (MADPSAYN6T)
Authority=Developer ID Certification Authority
Authority=Apple Root CA
Timestamp=Jun 28, 2026 at 14:01:57
Notarization Ticket=stapled
Info.plist entries=27
TeamIdentifier=MADPSAYN6T
Runtime Version=15.5.0
Sealed Resources version=2 rules=13 files=208
Internal requirements count=1 size=188
```

To inspect certificate details for a signed application, extract the embedded certificates with `codesign` and decode them with `openssl`:

```console
$ codesign -d --extract-certificates ~/Applications/Tor\ Browser.app
Executable=/Users/user1/Applications/Tor Browser.app/Contents/MacOS/firefox

$ file codesign*
codesign0: Certificate, Version=3
codesign1: Certificate, Version=3
codesign2: Certificate, Version=3 Certificate, Version=02

$ openssl x509 -inform der -in codesign0 -subject -issuer -startdate -enddate -noout
subject= /UID=MADPSAYN6T/CN=Developer ID Application: The Tor Project, Inc (MADPSAYN6T)/OU=MADPSAYN6T/O=The Tor Project, Inc/C=US
issuer= /CN=Developer ID Certification Authority/OU=G2/O=Apple Inc./C=US
notBefore=Oct 11 17:57:47 2023 GMT
notAfter=Oct 11 17:57:46 2028 GMT

$ openssl x509 -inform der -in codesign0 -fingerprint -noout
SHA256 Fingerprint=76:3C:89:02:ED:CB:AD:8E:59:86:1E:93:D3:05:5B:28:F9:04:0C:96:03:8B:16:28:9F:38:64:ED:53:45:B4:DA
```

Tor Browser can use special connection methods called [pluggable transports](https://support.torproject.org/tor-browser/circumvention/) to make traffic harder to identify or block. This can be done by setting up a [relay](https://support.torproject.org/relays/) or using an existing [bridge](https://bridges.torproject.org/).

The Tor network provides [anonymity](https://www.privateinternetaccess.com/blog/2013/10/how-does-privacy-differ-from-anonymity-and-why-are-both-important/), which is not necessarily the same as privacy. The network does not defend against a global observer capable of traffic analysis and correlation. See also [Seeking Anonymity in an Internet Panopticon](https://bford.info/pub/net/panopticon-cacm.pdf) and [Traffic Correlation on Tor by Realistic Adversaries](https://www.ohmygodel.com/publications/usersrouted-ccs13.pdf).

See [Tor Protocol Specification](https://spec.torproject.org/tor-spec/) for more information.

Also see [Invisible Internet Project (I2P)](https://geti2p.net/en/about/intro) and its [Tor comparison](https://geti2p.net/en/comparison/tor).

## VPN

Choose a VPN provider or self-hosted setup with a documented, modern protocol and well-audited clients. Avoid obsolete protocols such as [PPTP](https://en.wikipedia.org/wiki/Point-to-Point_Tunneling_Protocol#Security) in favor of [WireGuard](https://www.wireguard.com/) or [OpenVPN](https://en.wikipedia.org/wiki/OpenVPN).

It may be worthwhile to consider the geographical location of the VPN provider. See further discussion in [issue 114](https://github.com/drduh/macOS-Security-and-Privacy-Guide/issues/114).

### WireGuard

[WireGuard](https://www.wireguard.com/) is a VPN protocol with a small codebase and a [formally verified](https://www.wireguard.com/formal-verification/) cryptographic design, simpler to configure and audit than IPsec or OpenVPN.

Install the official [WireGuard app](https://apps.apple.com/us/app/wireguard/id1451685025) from the App Store to manage tunnels from the menu bar, or install the command-line tools with Homebrew:

```bash
brew install wireguard-tools
```

Generate a key pair for the client:

```bash
umask 077

wg genkey | tee privatekey | wg pubkey > publickey
```

Create a tunnel configuration, replacing the keys and addresses with values from your own server or provider:

```
[Interface]
PrivateKey = <contents of privatekey>
Address = 10.8.0.2/32
DNS = 10.8.0.1

[Peer]
PublicKey = <server public key>
AllowedIPs = 0.0.0.0/0, ::/0
Endpoint = vpn.example.org:51820
```

`AllowedIPs = 0.0.0.0/0, ::/0` routes all IPv4 and IPv6 traffic through the tunnel; narrower ranges enable split tunneling. See [wg-quick(8)](https://git.zx2c4.com/wireguard-tools/about/src/man/wg-quick.8) for all configuration options.

Import the configuration file into the WireGuard app and enable **On-Demand** so the tunnel activates whenever Wi-Fi or Ethernet is in use. Alternatively, activate the tunnel with the command-line tools:

```bash
sudo wg-quick up /path/to/wg0.conf
```

Verify the tunnel is active:

```bash
sudo wg show
```

To self-host a WireGuard server, see [trailofbits/algo](https://github.com/trailofbits/algo).

Some VPN clients may allow traffic to leave over another network interface if the VPN connection drops or is interrupted. See [scy/8122924](https://gist.github.com/scy/8122924) for an example on how to allow traffic only over VPN, or use pf rules to restrict traffic to the tunnel interface.

Also see this [technical overview](https://blog.timac.org/2018/0717-macos-vpn-architecture/) of the macOS built-in VPN L2TP/IPsec and [IKEv2](https://en.wikipedia.org/wiki/IKEv2) client.

## PGP/GPG

PGP is a standard for encrypting and signing data, especially email. It can protect message content between correspondents who correctly exchange and verify keys, but it does not protect metadata such as email recipients and subject lines.

GPG (GNU Privacy Guard) is a GPL-licensed, open-source program compliant with the PGP standard. It can verify software signatures and encrypt files [symmetrically](https://en.wikipedia.org/wiki/Symmetric-key_algorithm) or using [public keys](https://en.wikipedia.org/wiki/Public-key_cryptography).

Install GnuPG with Homebrew (`brew install gnupg`) or install [GPG Suite](https://gpgtools.org/).

Download [gpg.conf](https://github.com/drduh/YubiKey-Guide/blob/main/config/gpg.conf) to use recommended settings:

```bash
curl -o ~/.gnupg/gpg.conf \
  https://raw.githubusercontent.com/drduh/YubiKey-Guide/main/config/gpg.conf
```

See [drduh/YubiKey-Guide](https://github.com/drduh/YubiKey-Guide) to generate and manage credentials.

## Email

Email is not designed to provide strong privacy by default: message content may be retained by service providers, copied to recipients' mailboxes, forwarded, or exposed through account compromise. Metadata (including recipient, subject, timestamps, and mail server information) generally remains visible even when message content is encrypted.

### Thunderbird

[Thunderbird](https://www.thunderbird.net/) is a free and open-source email client with standard [IMAP](https://en.wikipedia.org/wiki/Internet_Message_Access_Protocol), [POP](https://en.wikipedia.org/wiki/Post_Office_Protocol), [CalDAV](https://en.wikipedia.org/wiki/CalDAV), and [CardDAV](https://en.wikipedia.org/wiki/CardDAV) support. It is a suitable choice for accessing mail and retaining local copies rather than depending exclusively on a provider's remote server.

Thunderbird includes support for [OpenPGP](https://support.mozilla.org/kb/openpgp-thunderbird-howto-and-faq) email encryption, which can protect message content and provide cryptographic [signatures](https://www.gnupg.org/gph/en/manual.html#AEN136). Always verify public-key fingerprints through an independent channel before relying on a key for sensitive communication.

The [archived messages feature](https://support.mozilla.org/kb/archived-messages) can move messages out of remote mail servers to a **Local Folder**, improving privacy.

## Messengers

### XMPP

[XMPP](https://en.wikipedia.org/wiki/XMPP) is an [open protocol](https://xmpp.org/extensions/) developed by the [IETF](https://www.ietf.org/) that supports cross-platform, federated messaging. There are many [client options](https://xmpp.org/getting-started/). Consider using one of the browser-based clients to take advantage of the browser's sandbox.

Depending on the provider, you might not need anything other than a username and password to set up an account.

XMPP is not end-to-end encrypted (E2EE) by default; use [OMEMO](https://omemo.top/) with a compatible client.

### Signal

[Signal](https://signal.org/) is a popular E2EE messenger whose [double-ratchet](https://signal.org/docs/specifications/doubleratchet/) protocol is used by many other applications including WhatsApp, Google Messages, and Facebook Messenger.

To use the Signal desktop app, Signal must first be installed on a phone.

See EFF's [Signal guide](https://ssd.eff.org/module/how-to-use-signal) for additional guidance.

### iMessage

[iMessage](https://en.wikipedia.org/wiki/IMessage) is Apple's first-party messenger. It requires an Apple Account to use.

Enable [Contact Key Verification](https://support.apple.com/118246) and verify contacts.

iMessage can be used with either a [phone number or an email](https://support.apple.com/108758#help).

> [!WARNING]
> By default, iCloud backup is enabled, which stores copies of message encryption keys on [Apple's servers](https://support.apple.com/102651) without E2EE. Either [disable iCloud backup](https://support.apple.com/guide/icloud/view-and-manage-backups-mm122d3ef202/1.0/icloud/1.0) or enable [Advanced Data Protection](https://support.apple.com/guide/security/advanced-data-protection-for-icloud-sec973254c5f) to prevent this. Remind messaging recipients to do the same.

## Malware

See [Methods of malware persistence on Mac OS X](https://www.virusbulletin.com/uploads/pdf/conference/vb2014/VB2014-Wardle.pdf) to learn how common macOS malware persists.

For examples of advanced macOS malware capabilities, see the [Hacking Team material](https://www.schneier.com/blog/archives/2015/07/hacking_team_is.html). For further analysis, see [root installation for MacOS](https://github.com/hackedteam/vector-macos-root), [support driver for Mac Agent](https://github.com/hackedteam/driver-macos) and [RCS Agent for Mac](https://github.com/hackedteam/core-macos).

Also see [A Brief Analysis of an RCS Implant Installer](https://objective-see.com/blog/blog_0x0D.html) and [reverse.put.as](https://reverse.put.as/2016/02/29/the-italian-morons-are-back-what-are-they-up-to-this-time/).

### Downloading Software

Applications from the App Store or [notarized by Apple](https://support.apple.com/guide/security/app-code-signing-process-sec3ad8e6e53/web) may reduce malware risk, but neither process guarantees safety. Apple performs automated checks on notarized apps, and App Store apps [undergo review](https://developer.apple.com/app-store/review/guidelines/). Otherwise, obtain software from sources identified by the developer as official, and verify the website or command-line download uses HTTPS.

### App Sandbox

Check if an application uses [App Sandbox](https://developer.apple.com/documentation/security/app_sandbox/protecting_user_data_with_app_sandbox):

```bash
codesign --display --entitlements - \
  /System/Applications/Calculator.app 2>&1 |
    grep -A2 com.apple.security.app-sandbox
```

With App Sandbox enabled, output should be:

```console
[Key] com.apple.security.app-sandbox
[Value]
    [Bool] true
```

**Activity Monitor** can also indicate whether it is enabled with the "Sandbox" column displayed:

```bash
defaults write com.apple.ActivityMonitor "UserColumnsPerTab v6.0" \
  -dict-add 0 '(Command, CPUUsage, CPUTime, Threads, IdleWakeUps, Architecture, GPUUsage, GPUTime, PID, UID, Sandbox, restricted)'
```

App Store software is required to use App Sandbox. Applications such as Google Chrome use their own [sandbox](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/design/sandbox.md) and might not use App Sandbox.

> [!NOTE]
> Sandboxing limits an application's default access, but entitlements and user-granted permissions can expand access.

### Hardened Runtime

Check if an application uses [Hardened Runtime](https://developer.apple.com/documentation/security/hardened_runtime):

```bash
codesign --display --verbose /path/to/application.app
```

If Hardened Runtime is enabled, `flags=0x10000(runtime)` will appear in output.

List all applications with this feature enabled:

```bash
for app in /Applications/*.app /System/Applications/*.app; do
  if codesign -dvv "$app" 2>&1 | grep -q 'flags=0x10000(runtime)'; then
    echo "$app"
  fi
done
```

**Activity Monitor** has the option to display a "Restricted" column which indicates a program is restricted from injecting code via macOS's [dynamic linker](https://pewpewthespells.com/blog/blocking_code_injection_on_ios_and_os_x.html).

Hardened Runtime is a prerequisite for notarization of distributed apps.

### Antivirus

To scan files and applications, consider uploading them to [VirusTotal](https://www.virustotal.com/gui/home/upload), keeping in mind this makes them publicly-viewable.

macOS includes built-in antivirus software called [XProtect](https://support.apple.com/guide/security/protecting-against-malware-sec469d47bd8), which runs in the background and updates signatures used to detect malware automatically. If malware is detected, XProtect attempts to remove and quarantine it.

Check XProtect update status:

```bash
xprotect version
```

Applications such as [BlockBlock](https://objective-see.com/products/blockblock.html) or [hazcod/maclaunch](https://github.com/hazcod/maclaunch) might help prevent or detect persistent malware.

Antivirus software can help detect common malware, but it may also increase attack surface because it often runs with extensive system privileges. Some products may also send telemetry or samples to the vendor.

See [Sophail: Applied attacks against Antivirus](https://lock.cmpxchg8b.com/sophailv2.pdf), [Analysis and Exploitation of an ESET Vulnerability](https://googleprojectzero.blogspot.ro/2015/06/analysis-and-exploitation-of-eset.html), [Popular Security Software Came Under Relentless NSA and GCHQ Attacks](https://theintercept.com/2015/06/22/nsa-gchq-targeted-kaspersky/), and [How Israel Caught Russian Hackers Scouring the World for U.S. Secrets](https://www.nytimes.com/2017/10/10/technology/kaspersky-lab-israel-russia-hacking.html).

### Gatekeeper

[Gatekeeper](https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web) verifies software notarization and provenance.

Gatekeeper warns when opening an application without notarization. It can be bypassed by selecting the application listed in **System Settings** > **Privacy & Security** after a failed attempt.

Check if Gatekeeper is enabled:

```bash
spctl --status --verbose
```

## System Integrity Protection

To verify System Integrity Protection is enabled, use the command `csrutil status`, which should return: `System Integrity Protection status: enabled.` Otherwise, [enable SIP](https://developer.apple.com/documentation/security/disabling_and_enabling_system_integrity_protection) using [Recovery Mode](https://support.apple.com/102518).

## Metadata and artifacts

macOS attaches metadata ([APFS extended attributes](https://en.wikipedia.org/wiki/Extended_file_attributes#macOS)) to files.

Certain metadata attributes can be viewed and removed with the [`mdls`](https://ss64.com/mac/mdls.html) and [`xattr`](https://ss64.com/mac/xattr.html) commands. Preference (`plist`) files can be read and modified with [`defaults`](https://ss64.com/mac/defaults.html).

System and application metadata can be found in:

- `~/Library/Preferences/`
- `~/Library/Containers/<APP>/Data/Library/Preferences`
- `/Library/Preferences`

Bluetooth information:

- `/Library/Preferences/com.apple.Bluetooth.plist`

Printer jobs cache:

- `/var/spool/cups`

Previously connected iOS devices:

- `/Users/$USER/Library/Preferences/com.apple.iPod.plist`
- `/Library/Preferences/com.apple.iPod.plist`

Finder preferences:

- `~/Library/Preferences/com.apple.finder.plist`
- `~/Library/Preferences/com.apple.sidebarlists.plist`

Diagnostic data:

- `/var/db/CoreDuet`
- `/var/db/diagnostics`
- `/var/db/systemstats`
- `/var/db/uuidtext`
- `/var/log/DiagnosticMessages`

Spelling and language suggestions:

- `~/Library/LanguageModeling`
- `~/Library/Spelling`
- `~/Library/Suggestions`

Application state:

- `~/Library/Saved\ Application\ State`
- `~/Library/Containers/<APPNAME>/Data/Library/Saved\ Application\ State`

Autosave metadata:

- `~/Library/Containers/<APP>/Data/Library/Autosave\ Information`
- `~/Library/Autosave\ Information`

Siri analytics:

- `~/Library/Assistant/SiriAnalytics.db`

QuickTime Player history:

- `~/Library/Containers/com.apple.QuickTimePlayerX/Data/Library/Preferences/com.apple.QuickTimePlayerX.plist`

Misc metadata:

- `~/Library/Containers/com.apple.appstore/Data/Library/Preferences/com.apple.commerce.knownclients.plist`
- `~/Library/Preferences/com.apple.commerce.plist`
- `~/Library/Preferences/com.apple.QuickTimePlayerX.plist`

## Authentication

The [Passwords](https://support.apple.com/guide/passwords/the-passwords-app-mchl901b1b95/mac) app creates [secure credentials](https://support.apple.com/guide/security/automatic-strong-passwords-secc84c811c4/web). It supports [passkeys](https://fidoalliance.org/passkeys/), which are credentials designed to resist phishing when used with compatible services.

[KeePassXC](https://keepassxc.org/) is an open-source, cross-platform password manager to consider. It supports strong authentication with compatible hardware tokens and a browser extension for entering credentials automatically.

Memorable passwords can be created with [Diceware](https://secure.research.vt.edu/diceware/).

Ensure online accounts have [multi-factor authentication](https://en.wikipedia.org/wiki/Multi-factor_authentication) enabled. Prefer phishing-resistant authentication, such as hardware tokens or passkeys with supported services. Authenticator apps are preferable to SMS codes, but any MFA is better than password-only authentication.

[YubiKey](https://www.yubico.com/products/) is a popular hardware authentication token. It can also store keys for encryption, signing and authentication tasks - see [drduh/YubiKey-Guide](https://github.com/drduh/YubiKey-Guide).

GnuPG can also manage passwords and other encrypted files - see [drduh/Purse](https://github.com/drduh/Purse) and [drduh/pwd.sh](https://github.com/drduh/pwd.sh).

## Backup

Encrypt files locally before backing them up to external media or online services.

Follow the [3-2-1 backup model](https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf): keep three copies of important data, store them on at least two different types of media, and keep at least one copy in a separate physical location.

### Time Machine

[Time Machine](https://support.apple.com/104984) is the built-in tool for handling backups on macOS. Use an external drive or network storage to create [encrypted](https://support.apple.com/guide/mac-help/keep-your-time-machine-backup-disk-secure-mh21241) backups.

### GnuPG

[GnuPG](https://www.gnupg.org/) can be used with a password or public key, with the private key stored on [YubiKey](https://github.com/drduh/YubiKey-Guide).

Compress and encrypt a directory using a password:

```bash
tar zcvf - ~/Downloads |
  gpg -c > ~/Downloads/backup-$(date +%F-%H%M%S).tar.gz.gpg
```

Decrypt and decompress the directory:

```bash
gpg -o ~/Downloads/decrypted-backup.tar.gz -d ~/Downloads/backup-*.tar.gz.gpg
tar zxvf ~/Downloads/decrypted-backup.tar.gz
```

### Disk Utility

Encrypted volumes can be created using [Disk Utility](https://support.apple.com/guide/disk-utility/toc) or `hdiutil`:

```bash
hdiutil create -size 50m -encryption AES-256 -volname "secretStuff" ~/Downloads/encrypted.dmg
hdiutil mount ~/Downloads/encrypted.dmg
cp -v ~/Documents/passwords.txt /Volumes/secretStuff
hdiutil eject /Volumes/secretStuff
```

### Other

[Tresorit](https://tresorit.com/) and [restic](https://restic.net/) may also be of interest.

## Wi-Fi

Wi-Fi network names, called SSIDs, and device probe behavior can reveal information about nearby and previously-used networks. [Hidden networks](https://support.apple.com/guide/security/wi-fi-privacy-with-apple-devices-sec31e483abf/web#sec059998a98) do not provide meaningful privacy and can cause devices to actively probe for them.

Set a [private Wi-Fi address](https://support.apple.com/guide/mac-help/use-a-private-wi-fi-address-on-mac-mchlb1cb3eb4/mac) to reduce network tracking.

Set wireless network security to [WPA3](https://en.wikipedia.org/wiki/WPA3#WPA3). Follow [Apple guidance](https://support.apple.com/102766) to set recommended settings for routers and access points.

## SSH

For remote SSH connections, use a unique SSH key protected by a passphrase or a hardware token, verify server host keys, and avoid password-based authentication. See [drduh/config/ssh_config](https://github.com/drduh/config/blob/main/ssh_config) for recommended client options.

An SSH tunnel can securely route traffic through another computer, similar to a VPN. To use Privoxy running on a remote host on port 8118:

```bash
ssh -C -L 5555:127.0.0.1:8118 you@remote-host.tld
sudo networksetup -setwebproxy "Wi-Fi" 127.0.0.1 5555
sudo networksetup -setsecurewebproxy "Wi-Fi" 127.0.0.1 5555
```

Or to use an SSH connection as a [SOCKS proxy](https://www.mikeash.com/ssh_socks.html):

```bash
ssh -NCD 3000 you@remote-host.tld
```

By default, macOS does not have [Remote Login](https://support.apple.com/guide/mac-help/allow-a-remote-computer-to-access-your-mac-mchlp1066/mac) (SSH server) enabled.

To enable SSH and allow incoming connections, use **System Settings** > **General** > **Sharing** or the command:

```bash
sudo launchctl load -w /System/Library/LaunchDaemons/ssh.plist
```

Disable password authentication and consider further [hardening](https://stribika.github.io/2015/01/04/secure-secure-shell.html) the SSH server configuration. See [drduh/config/sshd_config](https://github.com/drduh/config/blob/main/sshd_config) for recommended options.

Confirm the SSH server is running:

```bash
sudo lsof -Pni TCP:22
```

## Physical access

Do not leave the computer unattended in unsafe locations. A skilled attacker with unsupervised physical access could install a [firmware implant](https://trmm.net/Thunderstrike_31c3) to record keystrokes, including passwords. Using a Mac with a built-in keyboard or a bluetooth keyboard makes this more difficult as many off-the-shelf versions of this attack are designed to be plugged in between a USB keyboard and the computer.

To reduce the consequences of theft while a Mac is in use, consider using [buskill/buskill-app](https://github.com/buskill/buskill-app) or [Lennolium/swiftGuard](https://github.com/Lennolium/swiftGuard).

Consider purchasing a privacy screen/filter for use in public.

[Nail polish](https://trmm.net/Glitter) and tamper-evidence seals can be applied to components to detect tampering.

## Monitoring

### Logs

Monitor system logs with [Console](https://support.apple.com/guide/console/toc) or the `log stream` command.

Print all system logs from the last 5 minutes in classic syslog format:

```bash
log show --last 5m --style syslog
```

Output as JSON array:

```bash
log show --last 5m --style json
```

Output newline-delimited JSON (one JSON object per line); required for [`jq`](https://jqlang.org/):

```bash
log show --last 5m --style ndjson
```

Filter messages by subsystem, for example from `com.apple.SoftwareUpdate`:

```bash
log show --last 1h --style json \
  --predicate 'subsystem == "com.apple.SoftwareUpdate"'
```

Filter messages by content, for example containing `failed`:

```bash
log show --last 1h --predicate 'eventMessage CONTAINS "failed"'
```

Case-insensitive message filtering:

```bash
log show --last 1h --predicate 'eventMessage CONTAINS[c] "error"'
```

Count distinct error messages with `jq`:

```bash
log show --last 1h --style ndjson \
  --predicate 'eventMessage CONTAINS[c] "error"' |
  jq -r '.eventMessage' | sort | uniq -c | sort -nr | head -100
```

Export logs to an archive, which can be opened with Console:

```bash
log collect --last 1h --output ~/Downloads/logs-$(date +%F-%H%M).logarchive
```

### DTrace

[System Integrity Protection](https://github.com/drduh/macOS-Security-and-Privacy-Guide#system-integrity-protection) interferes with [DTrace](https://en.wikipedia.org/wiki/DTrace) and must be [partially disabled](https://eclecticlight.co/2024/08/21/controlling-system-integrity-protection-using-csrutil-a-reference/) before use.

- `iosnoop` monitors disk I/O
- `opensnoop` monitors file opens
- `execsnoop` monitors processes
- `errinfo` monitors failed system calls
- `dtruss` monitors all system calls

See `man -k dtrace` for more information.

### Processes

List running processes with [Activity Monitor](https://support.apple.com/guide/activity-monitor/toc) or the `ps` command.

### Endpoint Security

Inspect process execution in real-time with `eslogger` and [`jq`](https://jqlang.org/):

```bash
printf 'TIME\t\t\t\tPID\tPPID\tUID\tCOMMAND\n'
sudo eslogger exec | jq -r '
  [ .time,
    .process.audit_token.pid,
    .process.ppid,
    .process.audit_token.euid,
   (.event.exec.args | join(" "))
  ] | @tsv'
```

Format and print events in JSON, also saving them to a dated log file for later analysis:

```bash
mkdir ~/eslogs
sudo eslogger exec | jq -c --unbuffered '
  {
    time: .time,
    pid:  .process.audit_token.pid,
    ppid: .process.ppid,
    uid:  .process.audit_token.euid,
    sys:  .process.is_platform_binary,
    team: .process.team_id,
    sign: .process.signing_id,
    path: .process.executable.path,
    cmd:  .event.exec.args
  }' |
  tee -a ~/eslogs/exec-$(hostname)-$(date +%Y%m%d%H%M).log
```

Inspect logs for all `curl` commands:

```bash
jq 'select(.cmd | index("curl")) | .cmd | join(" ")' ~/eslogs/exec-*.log
```

Include exec user and app ids, sort by count:

```bash
jq -s --arg command "curl" '
  map(
    select(.cmd | index($command))
    | {
        uid,
        aid: (.team // .sign),
        cmd: (.cmd | join(" "))
      }
  )
  | group_by([.uid, .aid, .cmd])
  | map({
      cnt: length,
      uid: .[0].uid,
      aid: .[0].aid,
      cmd: .[0].cmd
    })
  | sort_by(-.cnt)
' ~/eslogs/exec-*.log
```

**New!** [drduh/mess](https://github.com/drduh/mess) - a free and open source security system for your personal Mac based on `eslogger`.

### Install history

Show package and system update install history:

```bash
system_profiler SPInstallHistoryDataType
```

Formatted with [`jq`](https://jqlang.org/):

```bash
system_profiler SPInstallHistoryDataType -json |
  jq -r '.SPInstallHistoryDataType[]
    | [(._name            // "n/a"),
       (.install_version  // "n/a"),
       (.install_date     // "n/a"),
       (.package_source   // "n/a")]
    | @tsv' | column -t -s $'\t'
```

Software update history can also be shown with:

```bash
softwareupdate --history
```

### Network

List open network connections with [`lsof`](https://www.unix.com/man_page/osx/8/lsof/):

```bash
sudo lsof -Pni
```

Show network protocol statistics with [`netstat`](https://www.unix.com/man_page/osx/1/netstat/):

```bash
sudo netstat -n -p tcp
sudo netstat -n -p udp | sort | uniq
```

Monitor TCP/UDP sockets and the routing table with [`nettop`](https://www.unix.com/man_page/osx/1/nettop/):

```bash
nettop -m tcp
nettop -m udp
nettop -m route
```

#### Wireshark

[Wireshark](https://www.wireshark.org/) can be used from the command line with [`tshark`](https://www.wireshark.org/docs/man-pages/tshark.html).

Replace `en0` with the active interface shown by `networksetup -listallhardwareports`.

> [!IMPORTANT]
> Capture traffic only on networks and systems you are authorized to monitor.

Monitor DNS:

```bash
/Applications/Wireshark.app/Contents/MacOS/tshark -i en0 \
  -Y "dns.flags.response == 1" -Tfields \
  -e frame.time_delta \
  -e dns.qry.name \
  -e dns.a \
  -Eseparator=,
```

Monitor HTTP:

```bash
/Applications/Wireshark.app/Contents/MacOS/tshark -i en0 \
  -Y "http.request or http.response" -Tfields \
  -e ip.dst \
  -e http.request.full_uri \
  -e http.request.method \
  -e http.response.code \
  -e http.response.phrase \
  -Eseparator=/s
```

Monitor TLS certificates:

```bash
/Applications/Wireshark.app/Contents/MacOS/tshark -i en0 \
  -Y "ssl.handshake.certificate" -Tfields \
  -e ip.src \
  -e x509sat.uTF8String \
  -e x509sat.printableString \
  -e x509sat.universalString \
  -e x509sat.IA5String \
  -e x509sat.teletexString \
  -Eseparator=/s -Equote=d
```

## Miscellaneous

### Screensaver

Set the screen to lock as soon as the screensaver starts:

```bash
defaults write com.apple.screensaver askForPassword -int 1
defaults write com.apple.screensaver askForPasswordDelay -int 0
```

### Diagnostic data

Disable [Diagnostics & Usage Data](https://support.apple.com/guide/mac-help/share-analytics-information-mac-apple-mh27990).

Disable crash reporter (the dialog which appears after an application crashes and prompts to report the problem to Apple):

```bash
defaults write com.apple.CrashReporter DialogType none
```

### Media player

Use [QuickTime Player](https://en.wikipedia.org/wiki/Quicktime_player), the built-in media application, for playing music and video files. It uses [App Sandbox](https://developer.apple.com/documentation/security/app_sandbox/protecting_user_data_with_app_sandbox), [Hardened Runtime](https://developer.apple.com/documentation/xcode/configuring-the-hardened-runtime), and benefits from the [Signed System Volume](https://support.apple.com/guide/security/signed-system-volume-security-secd698747c9/web) as part of the base system.

### File handlers

Manage [default file handlers](https://support.apple.com/guide/mac-help/choose-an-app-to-open-a-file-on-mac-mh35597) to reduce risk of opening certain file types.

Change the default app for script files so that opening them displays their contents instead of executing them.

In Finder, locate and select any .sh file, right-click on it and select Get Info or press <kbd>Command</kbd> + <kbd>I</kbd>. In the "Open with" section, select TextEdit from the dropdown menu. If it is not listed, select "Other..." and Applications > TextEdit.app. Select "Change All..." and confirm by selecting Continue.

### Finder options

Show hidden files and the Library folder in Finder:

```bash
defaults write com.apple.finder AppleShowAllFiles -bool true
chflags nohidden ~/Library
```

Show all filename extensions:

```bash
defaults write NSGlobalDomain AppleShowAllExtensions -bool true
```

Do not default to saving documents to iCloud:

```bash
defaults write NSGlobalDomain NSDocumentSaveNewDocumentsToCloud -bool false
```

### Custom umask

Set a [custom umask](https://support.apple.com/101914):

```bash
sudo launchctl config user umask 077
```

Reboot, then create a file/directory and verify permissions (macOS default allows 'group/other' read access):

```console
$ ls -ld umask*
drwx------@ 2 user1 staff  64 Jul 26 12:00 umask.dir
-rw-------@ 1 user1 staff  32 Jul 26 12:00 umask.txt
```

### Keyboard entry

Enable [secure keyboard entry](https://support.apple.com/guide/terminal/use-secure-keyboard-entry-trml109) in Terminal (this may interfere with applications such as [TextExpander](https://smilesoftware.com/textexpander/secure-input)).

### Network hardening

Disable [Bonjour multicast advertisements](https://www.tenable.com/audits/items/CIS_Apple_macOS_10.13_v1.1.0_Level_2.audit:d9dcee7e4d2b8d2ee54f437158992d88) (this also disables AirPlay and AirPrint features):

```bash
sudo defaults write /Library/Preferences/com.apple.mDNSResponder \
  NoMulticastAdvertisements -bool YES
```

[Disable Handoff](https://support.apple.com/guide/mac-help/change-airdrop-handoff-settings-mchl6a407f99) and [Bluetooth](https://support.apple.com/guide/mac-help/turn-bluetooth-on-or-off-blth1008) features.

### Sudoers

macOS comes with this line in `/etc/sudoers`:

```bash
Defaults env_keep += "HOME MAIL"
```

This prevents sudo from changing HOME when privileges are elevated. As a result, programs run with sudo may use configuration files from the invoking user's home directory. Consider removing `HOME` from `env_keep` unless this behavior is specifically required.

To retain the convenience of the root user having a non-root user's home directory, append an export line to `/var/root/.zshrc`, e.g.:

```bash
export HOME=/Users/user1
```

## Related software

Software | Category | Description
:-: | :-: | :-
[lynis](https://github.com/CISOfy/lynis) | Audit scanner | Cross-platform security-auditing tool that checks system configuration and suggests hardening improvements.
[zentral](https://github.com/zentralopensource/zentral) | Monitoring & configuration platform | Fleet-management server for macOS endpoints; collects inventory, events, audits, and osquery results. Best suited to managed environments.
[osquery](https://github.com/osquery/osquery) | Monitoring engine | Exposes operating-system state as SQL tables, enabling repeatable checks of processes, users, launch items, network connections, and more.
[pareto-mac](https://github.com/paretoSecurity/pareto-mac) | Audit scanner | Menu-bar application that checks a Mac against common baseline security recommendations.

## Additional resources

- [iCloud security and privacy overview](https://support.apple.com/102651)
- [EFF Surveillance Self-Defense Guide](https://ssd.eff.org/)
- [beerisgood/macOS_Hardening](https://github.com/beerisgood/macOS_Hardening)
- [Reverse Engineering macOS blog](https://reverse.put.as/)
- [Reverse Engineering Resources](http://samdmarshall.com/re.html)
- [Malwarebytes Blog](https://www.malwarebytes.com/blog)
- [Objective-See's Blog](https://objective-see.com/blog.html)
- [CIS Benchmarks](https://www.cisecurity.org/benchmark/apple_os/)
- [Apple Open Source](https://opensource.apple.com/)
- [iOS, The Future Of macOS, Freedom, Security And Privacy In An Increasingly Hostile Global Environment](https://gist.github.com/iosecure/357e724811fe04167332ef54e736670d)
